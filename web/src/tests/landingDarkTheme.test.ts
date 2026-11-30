import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '../../..');
const read = (relativePath: string) => readFileSync(resolve(repoRoot, relativePath), 'utf8');
const landingCss = read('web/src/features/landing/landing.css');
const tokensCss = read('docs/design-system/tokens.css');

function declarations(block: string): Record<string, string> {
  const result: Record<string, string> = {};
  for (const match of block.matchAll(/(--[a-z0-9-]+)\s*:\s*([^;]+);/g)) {
    result[match[1]] = match[2].trim();
  }
  return result;
}

function darkBlock(selector: string): Record<string, string> {
  const escaped = selector.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const pattern = new RegExp(`${escaped}[^{}]*\\{([^}]*)\\}`);
  const match = landingCss.match(pattern);
  if (!match) throw new Error(`landing.css is missing ${selector}`);
  return declarations(match[1]);
}

const explicitDark = darkBlock(":root[data-theme='dark'] .landing-page");
const systemDark = darkBlock(":root:not([data-theme='light']):not([data-theme='dark']) .landing-page");

const darkTokens: Record<string, string> = {};
for (const match of tokensCss.matchAll(/(--dark-[a-z0-9-]+)\s*:\s*(#[0-9a-fA-F]{6})\s*;/g)) {
  darkTokens[match[1]] = match[2];
}

function resolveValue(value: string): string {
  const reference = value.match(/^var\((--[a-z0-9-]+)\)$/);
  if (!reference) throw new Error(`Expected a token reference, found ${value}`);
  const resolved = darkTokens[reference[1]];
  if (!resolved) throw new Error(`tokens.css is missing ${reference[1]}`);
  return resolved;
}

function luminance(hex: string): number {
  const channels = [1, 3, 5]
    .map((start) => Number.parseInt(hex.slice(start, start + 2), 16) / 255)
    .map((value) => value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4);
  return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2];
}

function contrast(foreground: string, background: string): number {
  const first = luminance(foreground);
  const second = luminance(background);
  return (Math.max(first, second) + 0.05) / (Math.min(first, second) + 0.05);
}

describe('landing page dark theme', () => {
  it('mirrors the dark palette for explicit Dark and System-on-dark', () => {
    expect(Object.keys(explicitDark).length).toBeGreaterThan(0);
    expect(explicitDark).toEqual(systemDark);
    expect(landingCss).toMatch(/@media \(prefers-color-scheme: dark\)\s*\{\s*:root:not\(/);
    expect(landingCss).toContain(":root[data-theme='system'] .landing-page");
    for (const block of [explicitDark, systemDark]) {
      expect(JSON.stringify(block)).not.toMatch(/#[0-9a-fA-F]{3,8}/);
    }
  });

  it('follows the theme-aware document background instead of forcing cream', () => {
    const htmlRule = landingCss.split('\n').find((line) => line.startsWith('html:has(.landing-page)')) ?? '';
    const bodyRule = landingCss.split('\n').find((line) => line.startsWith('body:has(.landing-page)')) ?? '';
    expect(htmlRule).toContain('background: var(--caregiver-background)');
    expect(bodyRule).toContain('background: var(--caregiver-background)');
    expect(htmlRule + bodyRule).not.toMatch(/#[0-9a-fA-F]{3,8}/);
  });

  it('uses palette roles for the surfaces that used to be light-only literals', () => {
    for (const selector of [
      '.site-header', '.brand-mark', '.main-nav a', '.hero-photo-wrap', '.note-preview',
      '.workflow-card:nth-child(2)', '.workflow-card:nth-child(3)', '.mini-note',
      '.summary-card', '.source-quote', '.project-notice', '.cta-panel', '.hero-proof', '.site-footer',
    ]) {
      const rule = landingCss.split('\n').find((line) => line.startsWith(`.landing-page ${selector} {`));
      expect(rule, `missing rule for ${selector}`).toBeDefined();
      expect(rule).toMatch(/var\(--[a-z0-9-]+\)/);
      expect(rule).not.toMatch(/#[0-9a-fA-F]{3,8}/);
      expect(rule).not.toMatch(/rgba\((?:255|245),/);
    }
  });

  it('meets AA contrast for the dark landing text and control roles', () => {
    const value = (token: string) => resolveValue(explicitDark[token]);
    const pairs: Array<[string, string, string, string, number]> = [
      ['--ink', '--paper', value('--ink'), value('--paper'), 4.5],
      ['--ink', '--surface', value('--ink'), value('--surface'), 4.5],
      ['--muted', '--paper', value('--muted'), value('--paper'), 4.5],
      ['--muted', '--surface', value('--muted'), value('--surface'), 4.5],
      ['--forest', '--surface', value('--forest'), value('--surface'), 4.5],
      ['--ink', '--paper-deep', value('--ink'), value('--paper-deep'), 4.5],
      ['--on-forest', '--forest', value('--on-forest'), value('--forest'), 4.5],
      ['--dark-color-on-surface', '--forest-deep', resolveValue('var(--dark-color-on-surface)'), value('--forest-deep'), 4.5],
    ];
    const failures = pairs
      .filter(([, , foreground, background, required]) => contrast(foreground, background) < required)
      .map(([foregroundToken, backgroundToken, foreground, background]) =>
        `${foregroundToken} (${foreground}) on ${backgroundToken} (${background})`);
    expect(failures, failures.join('\n')).toEqual([]);
  });
});