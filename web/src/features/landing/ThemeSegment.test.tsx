import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { fireEvent, render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { ThemeProvider } from '../../app/ThemeProvider';
import { I18nProvider } from '../../i18n/I18nProvider';
import { ThemeSegment } from './ThemeSegment';

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '../../../..');
const segmentCss = readFileSync(resolve(repoRoot, 'web/src/features/landing/themeSegment.css'), 'utf8');

type Mode = 'system' | 'light' | 'dark';

function setup({ language = 'en', mode = 'system' }: { language?: 'en' | 'ar'; mode?: Mode } = {}) {
  window.localStorage.setItem('caregiver-language', language);
  window.localStorage.setItem('caregiver-theme-mode', mode);
  vi.stubGlobal('matchMedia', vi.fn(() => ({
    matches: false, media: '(prefers-color-scheme: dark)',
    addEventListener: vi.fn(), removeEventListener: vi.fn(), dispatchEvent: vi.fn(() => true),
  })));
  return render(<I18nProvider><ThemeProvider><ThemeSegment /></ThemeProvider></I18nProvider>);
}

const radios = () => screen.getAllByRole('radio');

beforeEach(() => window.localStorage.clear());
afterEach(() => {
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
  window.localStorage.clear();
});

describe('ThemeSegment', () => {
  it('renders three labelled radios inside a named radiogroup', () => {
    setup();
    expect(screen.getByRole('radiogroup', { name: 'Color theme' })).toBeInTheDocument();
    expect(radios()).toHaveLength(3);
    expect(radios().map((r) => r.getAttribute('aria-label'))).toEqual(['Light', 'Dark', 'System']);
    expect(radios().every((r) => r.querySelector('svg')?.getAttribute('aria-hidden') === 'true')).toBe(true);
  });

  it('checks the stored mode and gives only it tabindex 0', () => {
    setup({ mode: 'dark' });
    expect(screen.getByRole('radio', { name: 'Dark' })).toHaveAttribute('aria-checked', 'true');
    expect(radios().map((r) => r.getAttribute('tabindex'))).toEqual(['-1', '0', '-1']);
    expect(radios()[1].parentElement).toHaveAttribute('data-index', '1');
  });

  it('clicking a state writes it through ThemeProvider and moves the thumb', async () => {
    const user = userEvent.setup();
    setup({ mode: 'dark' });
    await user.click(screen.getByRole('radio', { name: 'System' }));
    expect(window.localStorage.getItem('caregiver-theme-mode')).toBe('system');
    expect(document.documentElement.dataset.theme).toBe('system');
    expect(screen.getByRole('radio', { name: 'System' })).toHaveAttribute('aria-checked', 'true');
    expect(radios()[2].parentElement).toHaveAttribute('data-index', '2');
  });

  it('ArrowRight selects the next option and wraps in LTR', () => {
    setup({ mode: 'light' });
    radios()[0].focus();
    fireEvent.keyDown(radios()[0], { key: 'ArrowRight' });
    expect(screen.getByRole('radio', { name: 'Dark' })).toHaveAttribute('aria-checked', 'true');
    expect(document.activeElement).toBe(radios()[1]);
    fireEvent.keyDown(radios()[1], { key: 'ArrowRight' });
    fireEvent.keyDown(radios()[2], { key: 'ArrowRight' });
    expect(screen.getByRole('radio', { name: 'Light' })).toHaveAttribute('aria-checked', 'true');
  });

  it('mirrors ArrowLeft/ArrowRight in RTL and translates all names', () => {
    setup({ language: 'ar', mode: 'light' });
    expect(screen.getByRole('radiogroup', { name: 'نمط المظهر' })).toBeInTheDocument();
    expect(radios().map((r) => r.getAttribute('aria-label'))).toEqual(['فاتح', 'داكن', 'النظام']);
    radios()[0].focus();
    fireEvent.keyDown(radios()[0], { key: 'ArrowLeft' });
    expect(screen.getByRole('radio', { name: 'داكن' })).toHaveAttribute('aria-checked', 'true');
  });

  it('supports Home, End, Space and Enter', () => {
    setup({ mode: 'system' });
    radios()[2].focus();
    fireEvent.keyDown(radios()[2], { key: 'Home' });
    expect(screen.getByRole('radio', { name: 'Light' })).toHaveAttribute('aria-checked', 'true');
    fireEvent.keyDown(radios()[0], { key: 'End' });
    expect(screen.getByRole('radio', { name: 'System' })).toHaveAttribute('aria-checked', 'true');
    radios()[1].focus();
    fireEvent.keyDown(radios()[1], { key: ' ' });
    expect(screen.getByRole('radio', { name: 'Dark' })).toHaveAttribute('aria-checked', 'true');
    fireEvent.keyDown(radios()[1], { key: 'Enter' });
    expect(screen.getByRole('radio', { name: 'Dark' })).toHaveAttribute('aria-checked', 'true');
  });

  it('supports ArrowUp and ArrowDown in DOM order', () => {
    setup({ mode: 'light' });
    fireEvent.keyDown(radios()[0], { key: 'ArrowUp' });
    expect(screen.getByRole('radio', { name: 'System' })).toHaveAttribute('aria-checked', 'true');
    fireEvent.keyDown(radios()[2], { key: 'ArrowDown' });
    expect(screen.getByRole('radio', { name: 'Light' })).toHaveAttribute('aria-checked', 'true');
  });
});

describe('themeSegment.css', () => {
  it('disables thumb animation for reduced-motion users', () => {
    expect(segmentCss).toMatch(/@media \(prefers-reduced-motion: reduce\)[\s\S]*?\.theme-segment__thumb\s*\{\s*transition:\s*none/);
  });

  it('mirrors the thumb in RTL', () => {
    expect(segmentCss).toContain("[dir='rtl'] .theme-segment__thumb");
  });

  it('keeps the focus ring above 3:1 through the shared outline token', () => {
    expect(segmentCss).toContain('outline: 3px solid var(--color-outline)');
  });
});