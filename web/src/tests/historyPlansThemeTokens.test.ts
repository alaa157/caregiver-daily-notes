import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '../../..');
const read = (relativePath: string) => readFileSync(resolve(repoRoot, relativePath), 'utf8');

const historyCss = read('web/src/features/history/history.css');
const plansCss = read('web/src/features/plans/plans.css');
const notesCss = read('web/src/features/notes/notes.css');
const tokensCss = read('docs/design-system/tokens.css').replace(/\/\*[\s\S]*?\*\//g, '');

type CssBlock = { selector: string; declarations: Record<string, string> };

function parseBlocks(css: string): CssBlock[] {
  return [...css.matchAll(/([^{}]+)\{([^{}]*)\}/g)].map((match) => ({
    selector: match[1].trim().replace(/\s+/g, ' '),
    declarations: Object.fromEntries(
      [...match[2].matchAll(/([\w-]+)\s*:\s*([^;]+)\s*(?:;|$)/g)].map((declaration) => [
        declaration[1],
        declaration[2].trim(),
      ]),
    ),
  }));
}

function declaration(css: string, selector: string, property: string): string {
  const blocks = parseBlocks(css);
  const rule = blocks.find((block) => block.selector === selector)
    ?? blocks.find((block) => block.selector.split(',').some((part) => part.trim() === selector));
  if (!rule) throw new Error(`Missing rule: ${selector}`);
  const value = rule.declarations[property];
  if (!value) throw new Error(`${selector} does not declare ${property}`);
  return value;
}

const tokenBlocks = parseBlocks(tokensCss);
const rootBlock = tokenBlocks.find((block) => block.selector === ':root')!;
const darkPalette = tokenBlocks.find((block) => '--dark-color-primary' in block.declarations)!;
const darkBlock = tokenBlocks.find((block) => block.selector === "[data-theme='dark']")!;
const systemDarkBlock = tokenBlocks.find((block) => block.selector.includes("[data-theme='system']"))!;

if (!rootBlock || !darkPalette || !darkBlock || !systemDarkBlock) {
  throw new Error('tokens.css must define light, dark and system-dark palette scopes.');
}

const modes: Array<{ name: string; tokens: Record<string, string> }> = [
  { name: 'light', tokens: rootBlock.declarations },
  { name: 'dark', tokens: { ...rootBlock.declarations, ...darkBlock.declarations } },
  { name: 'system-dark', tokens: { ...rootBlock.declarations, ...systemDarkBlock.declarations } },
];

function resolveToken(value: string, tokens: Record<string, string>): string {
  const reference = value.match(/^var\((--[\w-]+)\)$/);
  if (!reference) {
    if (!/^#[0-9a-fA-F]{3,8}$/.test(value)) throw new Error(`Expected a resolved color, received "${value}".`);
    return value;
  }
  const referenced = tokens[reference[1]] ?? darkPalette.declarations[reference[1]];
  if (!referenced) throw new Error(`Unresolved token ${reference[1]}.`);
  return resolveToken(referenced, tokens);
}

function luminance(hex: string): number {
  const raw = hex.slice(1);
  const full = raw.length === 3 ? [...raw].map((digit) => digit + digit).join('') : raw;
  const [red, green, blue] = [0, 2, 4]
    .map((offset) => Number.parseInt(full.slice(offset, offset + 2), 16) / 255)
    .map((channel) => channel <= 0.04045 ? channel / 12.92 : ((channel + 0.055) / 1.055) ** 2.4);
  return 0.2126 * red + 0.7152 * green + 0.0722 * blue;
}

function contrastRatio(foreground: string, background: string): number {
  const first = luminance(foreground);
  const second = luminance(background);
  return (Math.max(first, second) + 0.05) / (Math.min(first, second) + 0.05);
}

const themedTokens = [
  '--color-primary', '--color-outline', '--caregiver-primary', '--caregiver-muted',
  '--caregiver-success', '--caregiver-success-container', '--caregiver-warning',
  '--caregiver-warning-container', '--caregiver-surface', '--caregiver-border',
  '--caregiver-danger',
];

describe('history, plans and notes theme tokens', () => {
  it('tokenises the history disclosure colour, radio accent and focus ring', () => {
    expect(declaration(historyCss, '.history-date-mode input', 'accent-color')).toBe('var(--color-primary)');
    expect(declaration(historyCss, '.history-results h2:focus', 'outline')).toBe('2px solid var(--color-outline)');
    expect(declaration(historyCss, '.history-original summary', 'color')).toBe('var(--caregiver-success)');
  });

  it('tokenises plan badges, evidence links, confirmation and medication divider', () => {
    expect(declaration(plansCss, '.plan-status', 'color')).toBe('var(--caregiver-success)');
    expect(declaration(plansCss, '.plan-status', 'background')).toBe('var(--caregiver-success-container)');
    expect(declaration(plansCss, '.plan-status', 'border')).toBe('1px solid var(--caregiver-border-soft)');
    expect(declaration(plansCss, '.plan-status--suggested', 'color')).toBe('var(--caregiver-warning)');
    expect(declaration(plansCss, '.plan-status--suggested', 'background')).toBe('var(--caregiver-warning-container)');
    expect(declaration(plansCss, '.plan-status--suggested', 'border-color')).toBe('var(--caregiver-warning)');
    expect(declaration(plansCss, '.plan-references dt', 'color')).toBe('var(--caregiver-muted)');
    expect(declaration(plansCss, '.plan-references a', 'color')).toBe('var(--caregiver-primary)');
    expect(declaration(plansCss, '.plan-confirmation', 'background')).toBe('var(--caregiver-warning-container)');
    expect(declaration(plansCss, '.plan-confirmation', 'border')).toBe('1px solid var(--caregiver-warning)');
    expect(declaration(plansCss, '.plan-medications', 'border-inline-start')).toBe('3px solid var(--caregiver-success)');
    expect(declaration(plansCss, '.plan-editor h4:focus', 'outline')).toBe('2px solid var(--color-outline)');
    expect(declaration(plansCss, '.plans-page :where(h2, .plan-message, summary):focus', 'outline')).toBe('2px solid var(--color-outline)');
    expect(plansCss.match(/#[0-9a-fA-F]{3,8}/g)).toBeNull();
  });

  it('tokenises notes accents, muted values, dividers and error borders', () => {
    expect(declaration(notesCss, '.note-correction input', 'accent-color')).toBe('var(--color-primary)');
    expect(declaration(notesCss, '.note-progress', 'color')).toBe('var(--caregiver-muted)');
    expect(declaration(notesCss, '.correction-editor-field', 'border-block-start')).toBe('1px solid var(--caregiver-border)');
    expect(declaration(notesCss, '.structured-correction-event', 'border-block-start')).toBe('1px solid var(--caregiver-border)');
    expect(declaration(notesCss, '.correction-event-values dt', 'color')).toBe('var(--caregiver-muted)');
    expect(declaration(notesCss, '.effective-observations', 'border-block-end')).toBe('1px solid var(--caregiver-border)');
    expect(declaration(notesCss, '.obs-verification', 'border-block-start')).toBe('1px dashed var(--caregiver-border)');
    expect(declaration(notesCss, '.obs-field--error .obs-value-editor select', 'border-color')).toBe('var(--caregiver-danger)');
  });

  it('declares every token used by the fixes in all three theme scopes', () => {
    for (const token of themedTokens) {
      expect(rootBlock.declarations[token], `${token} is missing in light mode`).toBeDefined();
      expect(darkBlock.declarations[token], `${token} is missing in dark mode`).toBeDefined();
      expect(systemDarkBlock.declarations[token], `${token} is missing in system-dark mode`).toBeDefined();
    }
  });

  it('keeps the themed badge, link, accent and error pairs at AA contrast in every mode', () => {
    const pairs: Array<[string, string, number]> = [
      ['--caregiver-success', '--caregiver-success-container', 4.5],
      ['--caregiver-warning', '--caregiver-warning-container', 4.5],
      ['--caregiver-primary', '--caregiver-surface', 4.5],
      ['--caregiver-muted', '--caregiver-surface', 4.5],
      ['--caregiver-danger', '--caregiver-surface', 4.5],
      ['--color-primary', '--caregiver-surface', 3],
      ['--color-outline', '--caregiver-surface', 3],
    ];

    for (const mode of modes) {
      for (const [foregroundToken, backgroundToken, required] of pairs) {
        const foreground = resolveToken(mode.tokens[foregroundToken], mode.tokens);
        const background = resolveToken(mode.tokens[backgroundToken], mode.tokens);
        const ratio = contrastRatio(foreground, background);
        expect(ratio, `${mode.name}: ${foregroundToken} on ${backgroundToken} (${foreground} on ${background})`).toBeGreaterThanOrEqual(required);
      }
    }
  });
});