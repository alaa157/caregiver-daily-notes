import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '../../..');
const read = (relativePath: string) => readFileSync(resolve(repoRoot, relativePath), 'utf8');
const authCss = read('web/src/features/auth/auth.css');
const tokensCss = read('docs/design-system/tokens.css').replace(/\/\*[\s\S]*?\*\//g, '');
const loginSource = read('web/src/features/auth/LoginPage.tsx');
const signupSource = read('web/src/features/auth/SignupPage.tsx');

function blockBody(source: string, selector: string): string {
  const start = source.indexOf(selector + ' {');
  if (start < 0) throw new Error(`Missing CSS block: ${selector}`);
  const open = source.indexOf('{', start);
  const close = source.indexOf('}', open);
  return source.slice(open + 1, close);
}

function declarations(body: string): Record<string, string> {
  const result: Record<string, string> = {};
  for (const match of body.matchAll(/(--[\w-]+)\s*:\s*([^;]+);/g)) result[match[1]] = match[2].trim();
  return result;
}

const authPalette = declarations(blockBody(authCss, '.auth-screen'));
const lightTokens = declarations(blockBody(tokensCss, ':root'));
const darkTokens = declarations(blockBody(tokensCss, "[data-theme='dark']"));
const systemTokens = declarations(blockBody(tokensCss, "[data-theme='system']"));
const darkPalette = declarations(
  [...tokensCss.matchAll(/:root\s*\{([^{}]*)\}/g)]
    .map((match) => match[1])
    .find((body) => body.includes('--dark-color-primary')) ?? '',
);

type Mode = 'light' | 'dark' | 'system-dark';

function tokenValue(token: string, mode: Mode): string {
  const scope = mode === 'light' ? lightTokens : mode === 'dark' ? darkTokens : systemTokens;
  const raw = scope[token];
  if (!raw) throw new Error(`${mode} is missing ${token}`);
  const reference = raw.match(/^var\((--[\w-]+)\)$/);
  if (!reference) return raw;
  const resolved = darkPalette[reference[1]] ?? lightTokens[reference[1]];
  if (!resolved) throw new Error(`${mode} cannot resolve ${reference[1]}`);
  return resolved;
}

function channels(hex: string): number[] {
  const digits = hex.slice(1);
  const full = digits.length === 3 ? [...digits].map((digit) => digit + digit).join('') : digits;
  if (!/^[\da-fA-F]{6}$/.test(full)) throw new Error(`Expected a hex colour, got ${hex}`);
  return [0, 2, 4].map((index) => parseInt(full.slice(index, index + 2), 16) / 255);
}

function luminance(hex: string): number {
  const [red, green, blue] = channels(hex).map((value) =>
    value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4);
  return 0.2126 * red + 0.7152 * green + 0.0722 * blue;
}

function contrast(foreground: string, background: string): number {
  const first = luminance(foreground);
  const second = luminance(background);
  return (Math.max(first, second) + 0.05) / (Math.min(first, second) + 0.05);
}

describe('auth screen theming', () => {
  it('aliases the private palette to theme-aware design tokens', () => {
    for (const name of ['--paper', '--surface', '--ink', '--muted', '--forest', '--forest-deep', '--clay', '--line']) {
      expect(authPalette[name], name).toMatch(/^var\(--(?:caregiver|color)-[\w-]+\)$/);
    }
    expect(blockBody(authCss, '.auth-screen')).not.toMatch(/#[0-9a-fA-F]{3,8}/);
  });

  it('does not duplicate dark rules or nest a theme media query in the auth stylesheet', () => {
    expect(authCss).not.toMatch(/data-theme|prefers-color-scheme/);
  });

  it('only relies on tokens that define Light, explicit Dark and System-on-dark values', () => {
    const roles = new Set([
      ...Object.values(authPalette).map((value) => value.match(/^var\((--[\w-]+)\)$/)?.[1]),
      '--color-outline', '--color-surface-variant', '--caregiver-danger', '--caregiver-danger-border',
      '--caregiver-danger-container', '--caregiver-warning', '--caregiver-warning-container',
    ]);
    for (const role of roles) {
      if (!role) continue;
      expect(lightTokens[role], `${role} light`).toBeDefined();
      expect(darkTokens[role], `${role} dark`).toMatch(/^var\(--dark-/);
      expect(systemTokens[role], `${role} system`).toBe(darkTokens[role]);
    }
  });

  it('gives every login and signup input the same theme-aware rule', () => {
    expect(authCss).toContain('.auth-screen .auth-form .auth-field .auth-input {');
    expect(authCss).not.toMatch(/\.auth-screen \.auth-field > input/);
    expect(authCss).not.toMatch(/\.auth-screen \.auth-field \.auth-password-row > input/);
    for (const [name, source] of [['login', loginSource], ['signup', signupSource]]) {
      const inputs = source.split('<input').slice(1);
      expect(inputs.length, name).toBeGreaterThan(0);
      for (const input of inputs) {
        expect(input.slice(0, 220), `${name} input`).toContain('className="auth-input"');
      }
    }
    expect(authCss).toContain(":lang(ar) .auth-screen .auth-form input[type='email']");
  });

  it('maps control states and feedback surfaces to shared theme roles', () => {
    expect(authCss).toContain('border: 1px solid var(--color-outline)');
    expect(authCss).toContain('box-shadow: 0 0 0 3px color-mix(in srgb, var(--color-outline) 25%, transparent)');
    expect(authCss).toContain("input[aria-invalid='true'] { border-color: var(--caregiver-danger); }");
    expect(authCss).toContain('input[readonly] { background: var(--color-surface-variant); color: var(--ink); }');
    expect(authCss).toContain('background: var(--caregiver-warning-container); color: var(--caregiver-warning);');
    expect(authCss).toContain('background: var(--caregiver-danger-container); color: var(--caregiver-danger);');
    expect(authCss).toContain('border: 1px solid var(--caregiver-danger-border)');
    for (const literal of ['#f4e5db', '#f2f4ed', '#dcd7cb', '#a33231', '#8a9287', '#a5baa4']) {
      expect(authCss).not.toContain(literal);
    }
  });

  it('keeps auth text above 4.5:1 and controls above 3:1 in Light, Dark and System-on-dark', () => {
    const modes: Mode[] = ['light', 'dark', 'system-dark'];
    const textPairs = [
      ['--caregiver-ink', '--caregiver-background'],
      ['--caregiver-ink', '--caregiver-surface'],
      ['--caregiver-muted', '--caregiver-background'],
      ['--caregiver-muted', '--caregiver-surface'],
      ['--caregiver-ink', '--color-surface-variant'],
      ['--caregiver-warning', '--caregiver-warning-container'],
      ['--caregiver-warning', '--caregiver-background'],
      ['--caregiver-danger', '--caregiver-danger-container'],
      ['--caregiver-surface', '--caregiver-primary'],
    ];
    const controlPairs = [
      ['--color-outline', '--caregiver-surface'],
      ['--caregiver-primary', '--caregiver-background'],
    ];
    for (const mode of modes) {
      for (const [foreground, background] of textPairs) {
        const ratio = contrast(tokenValue(foreground, mode), tokenValue(background, mode));
        expect(ratio, `${mode}: ${foreground} on ${background}`).toBeGreaterThanOrEqual(4.5);
      }
      for (const [foreground, background] of controlPairs) {
        const ratio = contrast(tokenValue(foreground, mode), tokenValue(background, mode));
        expect(ratio, `${mode}: ${foreground} on ${background}`).toBeGreaterThanOrEqual(3);
      }
    }
  });
});