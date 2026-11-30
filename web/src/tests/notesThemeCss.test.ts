import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '../../..');
const read = (relativePath: string) => readFileSync(resolve(repoRoot, relativePath), 'utf8');
const notesCss = read('web/src/features/notes/notes.css');
const tokensCss = read('docs/design-system/tokens.css').replace(/\/\*[\s\S]*?\*\//g, '');
const designTokens = JSON.parse(read('docs/design-system/design-tokens.json'));

function rule(selector: string): Record<string, string> {
  const escaped = selector.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const match = notesCss.match(new RegExp(`(?:^|\\n)\\s*${escaped}\\s*\\{([^{}]*)\\}`));
  expect(match, `notes.css must define ${selector}`).not.toBeNull();
  const declarations: Record<string, string> = {};
  for (const declaration of match![1].matchAll(/([\w-]+)\s*:\s*([^;]+);/g)) {
    declarations[declaration[1]] = declaration[2].trim();
  }
  return declarations;
}

function tokenValue(scope: string, token: string): string {
  const start = tokensCss.indexOf(`${scope} {`);
  expect(start, `tokens.css must define ${scope}`).toBeGreaterThanOrEqual(0);
  const block = tokensCss.slice(start, tokensCss.indexOf('}', start));
  const declared = block.match(new RegExp(`${token}\\s*:\\s*([^;]+)`))?.[1].trim();
  if (!declared) throw new Error(`${scope} ${token} is missing in tokens.css`);
  const reference = declared.match(/^var\((--[^)]+)\)$/);
  const value = reference
    ? tokensCss.match(new RegExp(`${reference[1]}\\s*:\\s*(#[0-9a-fA-F]{3,8})`))?.[1]
    : declared;
  expect(value, `${scope} ${token} must resolve to a hex color`).toMatch(/^#[0-9a-fA-F]{3,8}$/);
  return value!;
}

function luminance(hex: string): number {
  const digits = hex.slice(1);
  const full = digits.length === 3 ? [...digits].map((digit) => digit + digit).join('') : digits;
  const channels = [0, 2, 4]
    .map((index) => Number.parseInt(full.slice(index, index + 2), 16) / 255)
    .map((value) => value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4);
  return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2];
}

function contrastRatio(foreground: string, background: string): number {
  const first = luminance(foreground);
  const second = luminance(background);
  return (Math.max(first, second) + 0.05) / (Math.min(first, second) + 0.05);
}

const themes = [':root', "[data-theme='dark']", "[data-theme='system']"];

describe('notes stylesheet theme tokens', () => {
  it('contains no hardcoded hex or rgb color literals', () => {
    expect(notesCss.match(/#[0-9a-fA-F]{3,8}\b|\brgba?\(/g)).toBeNull();
  });

  it('uses themed surfaces for cards, fields and the drawer', () => {
    expect(rule('.note-surface').background).toBe('var(--caregiver-surface)');
    expect(rule('.note-drawer').background).toBe('var(--color-background)');
    expect(rule('.note-drawer :focus-visible').outline).toBe('3px solid var(--color-outline)');
    expect(rule('.note-timeline-row :focus-visible').outline).toBe('3px solid var(--color-outline)');
    expect(notesCss).toMatch(/\.note-actions\s*\{[^}]*background:\s*var\(--color-surface\)/);
  });

  it('uses theme-aware tokens for labels, hints and error text', () => {
    const muted = [
      '.note-hint', '.note-values dt', '.correction-event-values dt',
      '.obs-state-label,\n.obs-verification-label',
      '.obs-state-hint,\n.obs-verification-hint,\n.obs-display-note',
      '.note-progress',
    ];
    for (const selector of muted) {
      expect(rule(selector).color, selector).toBe('var(--caregiver-muted)');
    }
    expect(rule('.obs-field-label').color).toBe('var(--caregiver-ink)');
    expect(rule('.note-error-text').color).toBe('var(--caregiver-danger)');
  });

  it('uses themed borders, backgrounds and ink for all form controls', () => {
    const control = rule('.note-field input:not([type=checkbox]), .note-field select, .note-field textarea');
    expect(control.border).toBe('1px solid var(--color-outline)');
    expect(control.background).toBe('var(--caregiver-surface)');
    expect(control.color).toBe('var(--caregiver-ink)');
    expect(rule('.note-field [aria-invalid=true]')['border-color']).toBe('var(--caregiver-danger)');
    expect(rule('.note-field :disabled').background).toBe('var(--color-surface-variant)');
    expect(rule('.note-field :disabled').color).toBe('var(--caregiver-ink)');

    const verificationSelect = rule('.obs-verification-select');
    expect(verificationSelect.border).toBe('1px solid var(--color-outline)');
    expect(verificationSelect.background).toBe('var(--caregiver-surface)');
    expect(verificationSelect.color).toBe('var(--caregiver-ink)');
    expect(rule(".obs-field--error .obs-state-group,\n.obs-field--error .obs-state-choice,\n.obs-field--error .obs-value-editor input,\n.obs-field--error .obs-value-editor select")['border-color']).toBe('var(--caregiver-danger)');
  });

  it('uses semantic feedback tokens for alerts, badges and legacy notices', () => {
    expect(rule('.note-error')).toMatchObject({
      color: 'var(--caregiver-danger)',
      background: 'var(--caregiver-danger-container)',
    });
    expect(rule('.note-success')).toMatchObject({
      color: 'var(--caregiver-success)',
      background: 'var(--caregiver-success-container)',
    });
    expect(rule('.note-notice')).toMatchObject({
      color: 'var(--caregiver-warning)',
      background: 'var(--caregiver-warning-container)',
    });
    expect(rule('.obs-legacy-badge')).toMatchObject({
      color: 'var(--caregiver-warning)',
      background: 'var(--caregiver-warning-container)',
      border: '1px solid var(--caregiver-warning)',
    });
    expect(rule('.obs-field--legacy').background).toBe('var(--color-surface-container)');
    expect(rule('.obs-display-state')).toMatchObject({
      color: 'var(--caregiver-pill-gray-content)',
      background: 'var(--caregiver-pill-gray-container)',
    });
    expect(rule(".obs-display-state[data-state='RECORDED']")).toMatchObject({
      color: 'var(--caregiver-success)',
      background: 'var(--caregiver-success-container)',
    });
    expect(rule(".obs-display-state[data-state='UNKNOWN']")).toMatchObject({
      color: 'var(--caregiver-warning)',
      background: 'var(--caregiver-warning-container)',
    });
    expect(rule(".obs-display-state[data-state='NOT_RECORDED'],\n.obs-display-state[data-state='NOT_APPLICABLE']")).toMatchObject({
      color: 'var(--caregiver-pill-gray-content)',
      background: 'var(--caregiver-pill-gray-container)',
    });
    expect(rule(".obs-display-state--legacy,\n.obs-display-state[data-state='LEGACY_AMBIGUOUS']")).toMatchObject({
      color: 'var(--caregiver-warning)',
      background: 'var(--caregiver-warning-container)',
      border: '1px solid var(--caregiver-warning)',
    });
  });

  it('defines the drawer scrim token in light, dark and system themes', () => {
    expect(rule('.note-drawer-backdrop').background).toBe('var(--caregiver-scrim)');
    expect(tokensCss.match(/--caregiver-scrim:/g)).toHaveLength(3);
    expect(tokensCss.match(/--dark-caregiver-scrim:/g)).toHaveLength(1);
    expect(designTokens.color.caregiver.light.scrim.$value).toBe('rgb(17 29 22 / 55%)');
    expect(designTokens.color.caregiver.dark.scrim.$value).toBe('rgb(0 0 0 / 65%)');
  });

  it('keeps every note text state at AA contrast in all themes', () => {
    const textPairs = [
      ['--caregiver-ink', '--caregiver-surface'],
      ['--caregiver-muted', '--caregiver-surface'],
      ['--caregiver-ink', '--color-surface-variant'],
      ['--caregiver-danger', '--caregiver-surface'],
      ['--caregiver-danger', '--caregiver-danger-container'],
      ['--caregiver-success', '--caregiver-success-container'],
      ['--caregiver-warning', '--caregiver-warning-container'],
      ['--caregiver-pill-gray-content', '--caregiver-pill-gray-container'],
    ];
    for (const theme of themes) {
      for (const [foreground, background] of textPairs) {
        const ratio = contrastRatio(tokenValue(theme, foreground), tokenValue(theme, background));
        expect(ratio, `${theme}: ${foreground} on ${background}`).toBeGreaterThanOrEqual(4.5);
      }
      const border = tokenValue(theme, '--color-outline');
      const surface = tokenValue(theme, '--caregiver-surface');
      expect(contrastRatio(border, surface), `${theme}: control border`).toBeGreaterThanOrEqual(3);
    }
  });
});