import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { act, fireEvent, render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { ThemeProvider } from '../app/ThemeProvider';
import { I18nProvider } from '../i18n/I18nProvider';
import { ThemeMenuButton } from './ThemeMenuButton';

const here = dirname(fileURLToPath(import.meta.url));
const css = readFileSync(resolve(here, 'themeMenuButton.css'), 'utf8');

type Mode = 'system' | 'light' | 'dark';

function setup({ language = 'en', mode = 'system' }: { language?: 'en' | 'ar'; mode?: Mode } = {}) {
  window.localStorage.setItem('caregiver-language', language);
  window.localStorage.setItem('caregiver-theme-mode', mode);
  vi.stubGlobal('matchMedia', vi.fn(() => ({
    matches: false, media: '(prefers-color-scheme: dark)',
    addEventListener: vi.fn(), removeEventListener: vi.fn(), dispatchEvent: vi.fn(() => true),
  })));
  return render(
    <I18nProvider><ThemeProvider>
      <button type="button">before</button>
      <ThemeMenuButton />
      <button type="button">after</button>
    </ThemeProvider></I18nProvider>,
  );
}

const trigger = (name = 'Appearance') => screen.getByRole('button', { name });
const items = () => screen.getAllByRole('menuitemradio');
const item = (name: string) => screen.getByRole('menuitemradio', { name });

beforeEach(() => window.localStorage.clear());
afterEach(() => {
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
  window.localStorage.clear();
});

describe('ThemeMenuButton trigger', () => {
  it('renders one collapsed, icon-only button with a translated accessible name', () => {
    setup();
    const button = trigger();
    expect(screen.queryByRole('menu')).not.toBeInTheDocument();
    expect(button).toHaveAttribute('aria-haspopup', 'menu');
    expect(button).toHaveAttribute('aria-expanded', 'false');
    expect(button).not.toHaveAttribute('aria-controls');
    expect(button.textContent).toBe('');
    expect(button.querySelector('svg')).toHaveAttribute('aria-hidden', 'true');
  });

  it.each([
    ['light', 'Light'],
    ['dark', 'Dark'],
    ['system', 'System'],
  ] as const)('shows the %s icon on the trigger', (mode, label) => {
    setup({ mode });
    expect(trigger()).toHaveAttribute('data-mode', mode);
    fireEvent.click(trigger());
    // The trigger reuses the exact glyph that the matching menu option shows.
    expect(trigger().querySelector('svg')!.innerHTML).toBe(item(label).querySelector('svg')!.innerHTML);
  });

  it('does not change the mode or cycle when clicked', async () => {
    const user = userEvent.setup();
    setup({ mode: 'dark' });
    await user.click(trigger());
    await user.click(trigger());
    expect(window.localStorage.getItem('caregiver-theme-mode')).toBe('dark');
    expect(document.documentElement.dataset.theme).toBe('dark');
  });

  it('has the same icon-only footprint in English and Arabic', () => {
    const english = setup({ language: 'en' });
    const englishHtml = trigger().querySelector('svg')!.outerHTML;
    english.unmount();
    setup({ language: 'ar' });
    expect(trigger('المظهر').textContent).toBe('');
    expect(trigger('المظهر').querySelector('svg')!.outerHTML).toBe(englishHtml);
    expect(css).toMatch(/\.theme-menu__trigger\s*\{[^}]*width:\s*var\(--theme-menu-size\)[^}]*height:\s*var\(--theme-menu-size\)/);
  });
});

describe('ThemeMenuButton menu', () => {
  it('opens a named menu with exactly Light, Dark and System and marks the active one', async () => {
    const user = userEvent.setup();
    setup({ mode: 'dark' });
    await user.click(trigger());

    const menu = screen.getByRole('menu', { name: 'Color theme' });
    expect(trigger()).toHaveAttribute('aria-expanded', 'true');
    expect(trigger()).toHaveAttribute('aria-controls', menu.id);
    expect(items().map((node) => node.textContent)).toEqual(['Light', 'Dark', 'System']);
    expect(items().map((node) => node.getAttribute('aria-checked'))).toEqual(['false', 'true', 'false']);
    expect(document.activeElement).toBe(item('Dark'));
  });

  it.each([
    ['Light', 'light'],
    ['Dark', 'dark'],
    ['System', 'system'],
  ] as const)('choosing %s applies it immediately, persists, closes and refocuses the trigger', async (label, value) => {
    const user = userEvent.setup();
    setup({ mode: value === 'light' ? 'dark' : 'light' });
    await user.click(trigger());
    await user.click(item(label));

    expect(window.localStorage.getItem('caregiver-theme-mode')).toBe(value);
    expect(document.documentElement.dataset.theme).toBe(value);
    expect(screen.queryByRole('menu')).not.toBeInTheDocument();
    expect(trigger()).toHaveAttribute('aria-expanded', 'false');
    expect(trigger()).toHaveAttribute('data-mode', value);
    expect(document.activeElement).toBe(trigger());

    await user.click(trigger());
    expect(screen.getByRole('menuitemradio', { name: label })).toHaveAttribute('aria-checked', 'true');
  });

  it('follows cross-tab storage changes through the existing provider', () => {
    setup({ mode: 'light' });
    act(() => {
      window.dispatchEvent(new StorageEvent('storage', { key: 'caregiver-theme-mode', newValue: 'dark' }));
    });
    expect(trigger()).toHaveAttribute('data-mode', 'dark');
  });

  it('translates the trigger, menu and options in Arabic', async () => {
    const user = userEvent.setup();
    setup({ language: 'ar', mode: 'light' });
    await user.click(trigger('المظهر'));
    expect(screen.getByRole('menu', { name: 'نمط المظهر' })).toBeInTheDocument();
    expect(items().map((node) => node.textContent)).toEqual(['فاتح', 'داكن', 'النظام']);
    expect(item('فاتح')).toHaveAttribute('aria-checked', 'true');
  });
});

describe('ThemeMenuButton keyboard and focus', () => {
  it('opens from the keyboard onto the active option and selects with Enter', async () => {
    const user = userEvent.setup();
    setup({ mode: 'light' });
    trigger().focus();
    await user.keyboard('{Enter}');
    expect(document.activeElement).toBe(item('Light'));
    await user.keyboard('{ArrowDown}{Enter}');
    expect(document.documentElement.dataset.theme).toBe('dark');
    expect(document.activeElement).toBe(trigger());
    expect(screen.queryByRole('menu')).not.toBeInTheDocument();
  });

  it('opens with Space and with ArrowDown or ArrowUp', async () => {
    const user = userEvent.setup();
    setup({ mode: 'system' });
    trigger().focus();
    await user.keyboard(' ');
    expect(screen.getByRole('menu')).toBeInTheDocument();
    await user.keyboard('{Escape}');
    await user.keyboard('{ArrowDown}');
    expect(document.activeElement).toBe(item('System'));
    await user.keyboard('{Escape}');
    await user.keyboard('{ArrowUp}');
    expect(screen.getByRole('menu')).toBeInTheDocument();
  });

  it('moves with arrows (wrapping), Home and End without selecting', async () => {
    const user = userEvent.setup();
    setup({ mode: 'light' });
    trigger().focus();
    await user.keyboard('{Enter}');
    await user.keyboard('{ArrowUp}');
    expect(document.activeElement).toBe(item('System'));
    await user.keyboard('{ArrowDown}');
    expect(document.activeElement).toBe(item('Light'));
    await user.keyboard('{End}');
    expect(document.activeElement).toBe(item('System'));
    await user.keyboard('{Home}');
    expect(document.activeElement).toBe(item('Light'));
    expect(window.localStorage.getItem('caregiver-theme-mode')).toBe('light');
  });

  it('closes on Escape, restores focus to the trigger and keeps the mode', async () => {
    const user = userEvent.setup();
    setup({ mode: 'dark' });
    await user.click(trigger());
    await user.keyboard('{Escape}');
    expect(screen.queryByRole('menu')).not.toBeInTheDocument();
    expect(document.activeElement).toBe(trigger());
    expect(window.localStorage.getItem('caregiver-theme-mode')).toBe('dark');
  });

  it('keeps Escape from reaching page-level handlers while the menu is open', async () => {
    const user = userEvent.setup();
    const pageHandler = vi.fn();
    document.addEventListener('keydown', pageHandler);
    setup();
    await user.click(trigger());
    await user.keyboard('{Escape}');
    document.removeEventListener('keydown', pageHandler);
    expect(pageHandler).not.toHaveBeenCalled();
  });

  it('closes on Tab and continues from the trigger', async () => {
    const user = userEvent.setup();
    setup();
    await user.click(trigger());
    await user.tab();
    expect(screen.queryByRole('menu')).not.toBeInTheDocument();
    expect(document.activeElement).toBe(screen.getByRole('button', { name: 'after' }));
  });

  it('closes on an outside pointer press without moving focus back', async () => {
    const user = userEvent.setup();
    setup();
    await user.click(trigger());
    await user.click(screen.getByRole('button', { name: 'before' }));
    expect(screen.queryByRole('menu')).not.toBeInTheDocument();
    expect(document.activeElement).toBe(screen.getByRole('button', { name: 'before' }));
  });

  it('toggles closed when the trigger is pressed again and ignores presses inside the menu', async () => {
    const user = userEvent.setup();
    setup();
    await user.click(trigger());
    await user.click(screen.getByRole('menu'));
    expect(screen.getByRole('menu')).toBeInTheDocument();
    await user.click(trigger());
    expect(screen.queryByRole('menu')).not.toBeInTheDocument();
  });
});

describe('themeMenuButton.css', () => {
  it('anchors the popover with logical properties so RTL mirrors it', () => {
    expect(css).toContain("inset-inline-end: 0");
    expect(css).toContain("inset-inline-start: 0");
    expect(css).not.toMatch(/\b(?:left|right)\s*:/);
  });

  it('only animates when reduced motion is not requested', () => {
    const outside = css.replace(/@media \(prefers-reduced-motion: no-preference\)\s*\{[\s\S]*?\n\}\n/, '');
    expect(css).toMatch(/@media \(prefers-reduced-motion: no-preference\)[\s\S]*animation:\s*theme-menu-in/);
    expect(outside).not.toMatch(/\banimation\s*:/);
    expect(outside).not.toMatch(/\btransition\s*:/);
  });

  it('keeps a visible focus ring through the shared outline token', () => {
    expect(css).toContain('outline: 3px solid var(--color-outline)');
  });

  it('supports forced colors and touch-sized controls', () => {
    expect(css).toMatch(/@media \(forced-colors: active\)[\s\S]*Highlight/);
    expect(css).toContain('--theme-menu-size: 44px');
    expect(css).toMatch(/\.theme-menu__item\s*\{[^}]*min-height:\s*44px/);
  });

  it('uses design tokens only, with no hardcoded colours', () => {
    expect(css).not.toMatch(/#[0-9a-fA-F]{3,8}\b/);
    expect(css).not.toMatch(/\b(?:rgb|rgba|hsl)\(/);
  });
});
