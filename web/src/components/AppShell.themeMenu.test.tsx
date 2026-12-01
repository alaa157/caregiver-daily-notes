import { render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { App } from '../app/App';
import { I18nProvider } from '../i18n/I18nProvider';
import { ApiProvider } from '../lib/api';
import { useAuth } from '../features/auth/AuthProvider';
import { jsonResponse } from '../tests/authFixtures';

vi.mock('../features/auth/AuthProvider', async (importOriginal) => {
  const actual = await importOriginal<typeof import('../features/auth/AuthProvider')>();
  return { ...actual, useAuth: vi.fn(), useAuthStatus: vi.fn(() => 'authenticated') };
});

const logout = vi.fn();

function renderApp(path: string, language: 'en' | 'ar' = 'en') {
  localStorage.setItem('caregiver-language', language);
  return render(<I18nProvider><ApiProvider config={{ apiBaseUrl: '' }}>
    <MemoryRouter initialEntries={[path]}><App /></MemoryRouter>
  </ApiProvider></I18nProvider>);
}

function topbar(container: HTMLElement) {
  const bar = container.querySelector<HTMLElement>('.app-topbar');
  if (!bar) throw new Error('Dashboard top bar not found');
  return bar;
}

describe('dashboard theme button', () => {
  beforeEach(() => {
    logout.mockClear();
    vi.stubGlobal('scrollTo', vi.fn());
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(jsonResponse([])));
    vi.mocked(useAuth).mockReturnValue({
      status: 'authenticated', reason: null, login: vi.fn(), register: vi.fn(), logout,
    } as ReturnType<typeof useAuth>);
  });

  it('shows the shared theme button in the top bar before the language switch, without opening the account menu', async () => {
    const { container } = renderApp('/app');
    // The dashboard is lazy-loaded inside Suspense; wait for its shell before querying it.
    const bar = await waitFor(() => topbar(container));
    const themeButton = await within(bar).findByRole('button', { name: 'Appearance' });
    const language = within(bar).getByRole('button', { name: 'التغيير إلى العربية' });

    expect(themeButton).toHaveClass('theme-menu__trigger');
    expect(themeButton.closest('.theme-menu')).toHaveClass('app-theme-menu');
    expect(themeButton.compareDocumentPosition(language) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();
    expect(container.querySelector<HTMLDetailsElement>('.app-account')!.open).toBe(false);
  });

  it('removes the old appearance selector from the account menu but keeps Settings and Sign out', async () => {
    const user = userEvent.setup();
    const { container } = renderApp('/app');
    await user.click(await screen.findByText('Account'));
    const panel = container.querySelector<HTMLElement>('.app-account-panel')!;

    expect(container.querySelector('#app-appearance')).toBeNull();
    expect(within(panel).queryByRole('combobox')).not.toBeInTheDocument();
    expect(within(panel).queryByText('Appearance')).not.toBeInTheDocument();
    expect(within(panel).getByRole('link', { name: 'Settings' })).toBeInTheDocument();
    await user.click(within(panel).getByRole('button', { name: 'Sign out' }));
    expect(logout).toHaveBeenCalledTimes(1);
  });

  it('has exactly one theme control on the dashboard', async () => {
    const { container } = renderApp('/app');
    await screen.findByRole('button', { name: 'Appearance' });

    expect(screen.getAllByRole('button', { name: 'Appearance' })).toHaveLength(1);
    expect(container.querySelectorAll('.theme-menu')).toHaveLength(1);
    expect(screen.queryByRole('combobox', { name: 'Appearance' })).not.toBeInTheDocument();
  });

  it('applies and persists the chosen mode and keeps the trigger and menu state in sync', async () => {
    const user = userEvent.setup();
    renderApp('/app');
    await user.click(await screen.findByRole('button', { name: 'Appearance' }));
    await user.click(screen.getByRole('menuitemradio', { name: 'Dark' }));

    expect(document.documentElement.dataset.theme).toBe('dark');
    expect(localStorage.getItem('caregiver-theme-mode')).toBe('dark');
    expect(screen.getByRole('button', { name: 'Appearance' })).toHaveAttribute('data-mode', 'dark');
    await user.click(screen.getByRole('button', { name: 'Appearance' }));
    expect(screen.getByRole('menuitemradio', { name: 'Dark' })).toHaveAttribute('aria-checked', 'true');
  });

  it('renders the same compact button in Arabic with translated labels', async () => {
    const user = userEvent.setup();
    const { container } = renderApp('/app', 'ar');
    const bar = await waitFor(() => topbar(container));
    const themeButton = await within(bar).findByRole('button', { name: 'المظهر' });

    expect(themeButton.textContent).toBe('');
    await user.click(themeButton);
    expect(screen.getByRole('menu', { name: 'نمط المظهر' })).toBeInTheDocument();
    expect(screen.getAllByRole('menuitemradio').map((node) => node.textContent)).toEqual(['فاتح', 'داكن', 'النظام']);
  });

  it('uses the same shared button in the public shell header instead of a native select', async () => {
    const { container } = renderApp('/page-that-does-not-exist');
    const header = container.querySelector<HTMLElement>('.site-header')!;

    expect(await within(header).findByRole('button', { name: 'Appearance' })).toHaveClass('theme-menu__trigger');
    expect(within(header).queryByRole('combobox')).not.toBeInTheDocument();
    expect(container.querySelector('.appearance-control')).toBeNull();
  });
});
