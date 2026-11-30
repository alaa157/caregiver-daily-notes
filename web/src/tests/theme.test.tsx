import { act, cleanup, fireEvent, render, screen } from '@testing-library/react';
import { useEffect, useLayoutEffect } from 'react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { THEME_COLORS, ThemeProvider, useTheme } from '../app/ThemeProvider';

type MediaChangeListener = (event: MediaQueryListEvent) => void;

let systemMatches = false;
let mediaListeners: Set<MediaChangeListener>;
let mediaQuery: MediaQueryList;
let legacyAddListener: ReturnType<typeof vi.fn> | undefined;
let legacyRemoveListener: ReturnType<typeof vi.fn> | undefined;

function configureMatchMedia({ legacy = false }: { legacy?: boolean } = {}) {
  systemMatches = false;
  mediaListeners = new Set();
  legacyAddListener = undefined;
  legacyRemoveListener = undefined;
  const modernListeners = {
    addEventListener: vi.fn((_type: string, listener: MediaChangeListener) => {
      mediaListeners.add(listener);
    }),
    removeEventListener: vi.fn((_type: string, listener: MediaChangeListener) => {
      mediaListeners.delete(listener);
    }),
  };
  if (legacy) {
    legacyAddListener = vi.fn((listener: MediaChangeListener) => {
      mediaListeners.add(listener);
    });
    legacyRemoveListener = vi.fn((listener: MediaChangeListener) => {
      mediaListeners.delete(listener);
    });
  }
  mediaQuery = {
    get matches() {
      return systemMatches;
    },
    media: '(prefers-color-scheme: dark)',
    onchange: null,
    ...(legacy
      ? { addListener: legacyAddListener, removeListener: legacyRemoveListener }
      : modernListeners),
    dispatchEvent: vi.fn(() => true),
  } as unknown as MediaQueryList;
  vi.stubGlobal('matchMedia', vi.fn(() => mediaQuery));
}

function setSystemPreference(isDark: boolean) {
  systemMatches = isDark;
  const event = { matches: isDark, media: '(prefers-color-scheme: dark)' } as MediaQueryListEvent;
  act(() => {
    for (const listener of mediaListeners) listener(event);
  });
}

function broadcastStoredMode(newValue: string | null, key = 'caregiver-theme-mode') {
  act(() => {
    window.dispatchEvent(new StorageEvent('storage', { key, newValue }));
  });
}

function ThemeCommitProbe({ onCommit }: { onCommit: (state: string) => void }) {
  const { mode, resolvedTheme } = useTheme();
  useLayoutEffect(() => {
    onCommit(`${mode}:${resolvedTheme}`);
  }, [mode, resolvedTheme, onCommit]);
  return null;
}

function ThemeProbe({ onPassiveTheme }: { onPassiveTheme?: (theme: string | undefined) => void }) {
  const { mode, resolvedTheme, setMode } = useTheme();

  useEffect(() => {
    onPassiveTheme?.(document.documentElement.dataset.theme);
  }, [onPassiveTheme]);

  return (
    <>
      <output data-testid="theme-state">{mode}:{resolvedTheme}</output>
      <button type="button" onClick={() => setMode('system')}>Set system</button>
      <button type="button" onClick={() => setMode('light')}>Set light</button>
      <button type="button" onClick={() => setMode('dark')}>Set dark</button>
    </>
  );
}

function renderThemeProvider(onPassiveTheme?: (theme: string | undefined) => void) {
  return render(<ThemeProvider><ThemeProbe onPassiveTheme={onPassiveTheme} /></ThemeProvider>);
}

function themeColor(): string | null {
  return document.querySelector('meta[name="theme-color"]')?.getAttribute('content') ?? null;
}

beforeEach(() => {
  window.localStorage.clear();
  delete document.documentElement.dataset.theme;
  let meta = document.querySelector('meta[name="theme-color"]');
  if (!meta) {
    meta = document.createElement('meta');
    meta.setAttribute('name', 'theme-color');
    document.head.appendChild(meta);
  }
  meta.setAttribute('content', THEME_COLORS.light);
  configureMatchMedia();
});

afterEach(() => {
  cleanup();
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
  window.localStorage.clear();
  delete document.documentElement.dataset.theme;
});

describe('ThemeProvider', () => {
  it('defaults to system mode', () => {
    renderThemeProvider();

    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:light');
    expect(document.documentElement.dataset.theme).toBe('system');
  });

  it('sets the browser theme colour from the stored mode on mount', () => {
    window.localStorage.setItem('caregiver-theme-mode', 'dark');
    renderThemeProvider();

    expect(themeColor()).toBe(THEME_COLORS.dark);
  });

  it('updates the browser theme colour on runtime switches', () => {
    renderThemeProvider();
    expect(themeColor()).toBe(THEME_COLORS.light);

    fireEvent.click(screen.getByRole('button', { name: 'Set dark' }));
    expect(themeColor()).toBe(THEME_COLORS.dark);

    fireEvent.click(screen.getByRole('button', { name: 'Set light' }));
    expect(themeColor()).toBe(THEME_COLORS.light);
  });

  it('updates the browser theme colour with the OS preference in system mode', () => {
    renderThemeProvider();
    expect(themeColor()).toBe(THEME_COLORS.light);

    setSystemPreference(true);
    expect(themeColor()).toBe(THEME_COLORS.dark);

    setSystemPreference(false);
    expect(themeColor()).toBe(THEME_COLORS.light);
  });

  it('follows operating system changes in system mode', () => {
    renderThemeProvider();
    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:light');

    setSystemPreference(true);
    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:dark');

    setSystemPreference(false);
    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:light');
  });

  it('keeps light mode when operating system changes', () => {
    window.localStorage.setItem('caregiver-theme-mode', 'light');
    renderThemeProvider();
    expect(screen.getByTestId('theme-state')).toHaveTextContent('light:light');

    setSystemPreference(true);
    expect(screen.getByTestId('theme-state')).toHaveTextContent('light:light');
    expect(document.documentElement.dataset.theme).toBe('light');
  });

  it('persists dark mode after remount', () => {
    const firstMount = renderThemeProvider();
    fireEvent.click(screen.getByRole('button', { name: 'Set dark' }));

    expect(window.localStorage.getItem('caregiver-theme-mode')).toBe('dark');
    expect(screen.getByTestId('theme-state')).toHaveTextContent('dark:dark');
    firstMount.unmount();

    renderThemeProvider();
    expect(screen.getByTestId('theme-state')).toHaveTextContent('dark:dark');
    expect(document.documentElement.dataset.theme).toBe('dark');
  });

  it('keeps dark mode when operating system changes', () => {
    window.localStorage.setItem('caregiver-theme-mode', 'dark');
    renderThemeProvider();

    setSystemPreference(true);
    expect(screen.getByTestId('theme-state')).toHaveTextContent('dark:dark');
    setSystemPreference(false);
    expect(screen.getByTestId('theme-state')).toHaveTextContent('dark:dark');
    expect(document.documentElement.dataset.theme).toBe('dark');
  });

  it('removes system listeners when switching to light or dark', () => {
    renderThemeProvider();
    expect(mediaListeners.size).toBe(1);

    fireEvent.click(screen.getByRole('button', { name: 'Set light' }));
    expect(mediaListeners.size).toBe(0);
    expect(mediaQuery.removeEventListener).toHaveBeenCalledTimes(1);

    fireEvent.click(screen.getByRole('button', { name: 'Set system' }));
    expect(mediaListeners.size).toBe(1);
    fireEvent.click(screen.getByRole('button', { name: 'Set dark' }));
    expect(mediaListeners.size).toBe(0);
    expect(mediaQuery.removeEventListener).toHaveBeenCalledTimes(2);
  });

  it('removes the system listener when the provider unmounts', () => {
    const view = renderThemeProvider();
    expect(mediaListeners.size).toBe(1);

    view.unmount();

    expect(mediaListeners.size).toBe(0);
    expect(mediaQuery.removeEventListener).toHaveBeenCalledTimes(1);
  });

  it('falls back to system mode for an invalid stored value', () => {
    window.localStorage.setItem('caregiver-theme-mode', 'sepia');
    renderThemeProvider();

    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:light');
    expect(document.documentElement.dataset.theme).toBe('system');
  });

  it('does not crash when localStorage reads or writes fail', () => {
    vi.spyOn(window.localStorage, 'getItem').mockImplementation(() => {
      throw new Error('storage read blocked');
    });
    vi.spyOn(window.localStorage, 'setItem').mockImplementation(() => {
      throw new Error('storage write blocked');
    });

    renderThemeProvider();
    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:light');

    fireEvent.click(screen.getByRole('button', { name: 'Set dark' }));
    expect(screen.getByTestId('theme-state')).toHaveTextContent('dark:dark');
    expect(document.documentElement.dataset.theme).toBe('dark');
  });

  it('treats missing matchMedia as a light system preference', () => {
    vi.stubGlobal('matchMedia', undefined);

    renderThemeProvider();

    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:light');
    expect(document.documentElement.dataset.theme).toBe('system');
  });

  it('applies the selected root theme before child passive effects', () => {
    const themesObservedByPassiveEffects: Array<string | undefined> = [];
    window.localStorage.setItem('caregiver-theme-mode', 'dark');

    renderThemeProvider((theme) => themesObservedByPassiveEffects.push(theme));
    expect(themesObservedByPassiveEffects).toEqual(['dark']);
    expect(document.documentElement.dataset.theme).toBe('dark');

    cleanup();
    themesObservedByPassiveEffects.length = 0;
    delete document.documentElement.dataset.theme;
    window.localStorage.setItem('caregiver-theme-mode', 'light');
    setSystemPreference(true);

    renderThemeProvider((theme) => themesObservedByPassiveEffects.push(theme));
    expect(themesObservedByPassiveEffects).toEqual(['light']);
    expect(document.documentElement.dataset.theme).toBe('light');
  });

  it('synchronizes the mode when another tab stores a preference', () => {
    renderThemeProvider();
    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:light');

    const setItem = vi.spyOn(window.localStorage, 'setItem');
    broadcastStoredMode('dark');

    expect(screen.getByTestId('theme-state')).toHaveTextContent('dark:dark');
    expect(document.documentElement.dataset.theme).toBe('dark');
    expect(themeColor()).toBe(THEME_COLORS.dark);
    expect(setItem).not.toHaveBeenCalled();
  });

  it('refreshes the OS preference when another tab selects system mode', () => {
    systemMatches = true;
    renderThemeProvider();
    fireEvent.click(screen.getByRole('button', { name: 'Set light' }));
    expect(screen.getByTestId('theme-state')).toHaveTextContent('light:light');

    broadcastStoredMode('system');

    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:dark');
    expect(themeColor()).toBe(THEME_COLORS.dark);
  });

  it('treats removed and invalid values from another tab as system mode', () => {
    window.localStorage.setItem('caregiver-theme-mode', 'dark');
    renderThemeProvider();
    expect(screen.getByTestId('theme-state')).toHaveTextContent('dark:dark');

    broadcastStoredMode('dark', 'caregiver-language');
    expect(screen.getByTestId('theme-state')).toHaveTextContent('dark:dark');

    broadcastStoredMode('sepia');
    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:light');
    expect(document.documentElement.dataset.theme).toBe('system');

    broadcastStoredMode('dark');
    expect(screen.getByTestId('theme-state')).toHaveTextContent('dark:dark');

    broadcastStoredMode(null);
    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:light');
  });

  it('removes the cross-tab storage listener on unmount', () => {
    const addEventListener = vi.spyOn(window, 'addEventListener');
    const removeEventListener = vi.spyOn(window, 'removeEventListener');
    const view = renderThemeProvider();

    expect(addEventListener).toHaveBeenCalledWith('storage', expect.any(Function));
    view.unmount();
    expect(removeEventListener).toHaveBeenCalledWith('storage', expect.any(Function));
  });

  it('resolves the current OS theme on the first commit when switching back to system', () => {
    window.localStorage.setItem('caregiver-theme-mode', 'dark');
    systemMatches = true;
    const commits: string[] = [];

    render(
      <ThemeProvider>
        <ThemeProbe />
        <ThemeCommitProbe onCommit={(state) => commits.push(state)} />
      </ThemeProvider>,
    );
    expect(commits).toEqual(['dark:dark']);

    fireEvent.click(screen.getByRole('button', { name: 'Set system' }));

    expect(commits).toEqual(['dark:dark', 'system:dark']);
    expect(themeColor()).toBe(THEME_COLORS.dark);
  });

  it('uses legacy matchMedia listeners when addEventListener is unavailable', () => {
    configureMatchMedia({ legacy: true });
    const view = renderThemeProvider();
    expect(legacyAddListener).toHaveBeenCalledTimes(1);
    expect(mediaListeners.size).toBe(1);

    setSystemPreference(true);
    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:dark');
    expect(themeColor()).toBe(THEME_COLORS.dark);

    view.unmount();
    expect(legacyRemoveListener).toHaveBeenCalledTimes(1);
    expect(mediaListeners.size).toBe(0);
  });

  it('does not crash when matchMedia exposes no change listener API', () => {
    vi.stubGlobal('matchMedia', vi.fn(() => ({
      matches: true,
      media: '(prefers-color-scheme: dark)',
    })));

    renderThemeProvider();

    expect(screen.getByTestId('theme-state')).toHaveTextContent('system:dark');
    expect(document.documentElement.dataset.theme).toBe('system');
  });
});