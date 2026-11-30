import { createContext, useContext, useLayoutEffect, useState, type ReactNode } from 'react';

export type ThemeMode = 'system' | 'light' | 'dark';

type ResolvedTheme = 'light' | 'dark';

interface ThemeContextValue {
  mode: ThemeMode;
  setMode: (mode: ThemeMode) => void;
  resolvedTheme: ResolvedTheme;
}

const STORAGE_KEY = 'caregiver-theme-mode';
const SYSTEM_COLOR_SCHEME_QUERY = '(prefers-color-scheme: dark)';

/** Browser-chrome colours, mirrored by the pre-paint bootstrap in index.html. */
export const THEME_COLORS = { light: '#fafaf6', dark: '#121616' } as const;

export function applyThemeColor(resolved: ResolvedTheme) {
  document.querySelector('meta[name="theme-color"]')
    ?.setAttribute('content', THEME_COLORS[resolved]);
}

const ThemeContext = createContext<ThemeContextValue | null>(null);

function parseMode(value: string | null): ThemeMode {
  return value === 'system' || value === 'light' || value === 'dark' ? value : 'system';
}

function readStoredMode(): ThemeMode {
  try {
    return parseMode(window.localStorage.getItem(STORAGE_KEY));
  } catch {
    // Storage may be unavailable; system mode remains the in-memory default.
  }
  return 'system';
}

function getSystemTheme(): ResolvedTheme {
  if (typeof window.matchMedia !== 'function') return 'light';
  return window.matchMedia(SYSTEM_COLOR_SCHEME_QUERY).matches ? 'dark' : 'light';
}

export function ThemeProvider({ children }: { children: ReactNode }) {
  const [mode, setModeState] = useState<ThemeMode>(readStoredMode);
  const [systemTheme, setSystemTheme] = useState<ResolvedTheme>(() =>
    mode === 'system' ? getSystemTheme() : 'light',
  );

  const setMode = (nextMode: ThemeMode) => {
    setModeState(nextMode);
    if (nextMode === 'system') setSystemTheme(getSystemTheme());
    try {
      window.localStorage.setItem(STORAGE_KEY, nextMode);
    } catch {
      // Keep the selected mode in memory when storage is unavailable.
    }
  };

  useLayoutEffect(() => {
    document.documentElement.dataset.theme = mode;

    if (mode !== 'system') return;

    if (typeof window.matchMedia !== 'function') {
      setSystemTheme((current) => current === 'light' ? current : 'light');
      return;
    }

    const mediaQuery = window.matchMedia(SYSTEM_COLOR_SCHEME_QUERY);
    const updateResolvedTheme = (isDark: boolean) => {
      const nextTheme = isDark ? 'dark' : 'light';
      setSystemTheme((current) => current === nextTheme ? current : nextTheme);
    };
    const handleChange = (event: MediaQueryListEvent) => updateResolvedTheme(event.matches);

    updateResolvedTheme(mediaQuery.matches);
    if (typeof mediaQuery.addEventListener === 'function') {
      mediaQuery.addEventListener('change', handleChange);
      return () => mediaQuery.removeEventListener('change', handleChange);
    }
    const legacyQuery = mediaQuery as MediaQueryList & {
      addListener: (listener: (event: MediaQueryListEvent) => void) => void;
      removeListener: (listener: (event: MediaQueryListEvent) => void) => void;
    };
    if (typeof legacyQuery.addListener !== 'function') return;
    legacyQuery.addListener(handleChange);
    return () => legacyQuery.removeListener(handleChange);
  }, [mode]);

  // Keep mobile browser chrome in sync with the resolved theme on every switch,
  // including changes to the OS preference while in system mode.
  useLayoutEffect(() => {
    applyThemeColor(mode === 'system' ? systemTheme : mode);
  }, [mode, systemTheme]);

  useLayoutEffect(() => {
    const handleStorage = (event: StorageEvent) => {
      if (event.key !== STORAGE_KEY) return;
      const nextMode = parseMode(event.newValue);
      setModeState(nextMode);
      if (nextMode === 'system') setSystemTheme(getSystemTheme());
    };
    window.addEventListener('storage', handleStorage);
    return () => window.removeEventListener('storage', handleStorage);
  }, []);

  return (
    <ThemeContext.Provider value={{ mode, setMode, resolvedTheme: mode === 'system' ? systemTheme : mode }}>
      {children}
    </ThemeContext.Provider>
  );
}

export function useTheme(): ThemeContextValue {
  const context = useContext(ThemeContext);
  if (!context) throw new Error('useTheme must be called within ThemeProvider.');
  return context;
}