import { expect, test, type Page } from '@playwright/test';
import { testToken } from '../src/tests/authFixtures';

const text = {
  en: { button: 'Appearance', dark: 'Dark', light: 'Light', system: 'System' },
  ar: { button: 'المظهر', dark: 'داكن', light: 'فاتح', system: 'النظام' },
} as const;

async function seed(page: Page, language: 'en' | 'ar', authenticated: boolean) {
  await page.addInitScript(({ locale, token, signedIn }) => {
    localStorage.setItem('caregiver-language', locale);
    if (signedIn) sessionStorage.setItem('caregiver-auth-session-v1', JSON.stringify({ token, baseUrl: '' }));
  }, { locale: language, token: testToken(), signedIn: authenticated });
  if (authenticated) {
    await page.route('**/api/**', (route) => {
      const path = new URL(route.request().url()).pathname;
      if (path === '/api/notes') return route.fulfill({ json: { content: [], number: 0, size: 20, totalElements: 0, totalPages: 0, first: true, last: true } });
      return route.fulfill({ json: [] });
    });
  }
}

async function expectCompactAndAnchored(page: Page, language: 'en' | 'ar') {
  const label = text[language];
  const trigger = page.getByRole('button', { name: label.button, exact: true });
  await expect(trigger).toBeVisible();
  const box = (await trigger.boundingBox())!;
  // Icon-only: identical footprint in both languages, and touch-sized.
  expect(box.width).toBeCloseTo(44, 0);
  expect(box.height).toBeCloseTo(44, 0);

  await trigger.click();
  const menu = page.getByRole('menu');
  await expect(menu).toBeVisible();
  const popover = (await menu.boundingBox())!;
  const viewport = page.viewportSize()!;
  expect(popover.x).toBeGreaterThanOrEqual(0);
  expect(popover.x + popover.width).toBeLessThanOrEqual(viewport.width);
  // The popover sits below its trigger.
  expect(popover.y).toBeGreaterThanOrEqual(box.y + box.height);
  await expect(page.getByRole('menuitemradio')).toHaveText([label.light, label.dark, label.system]);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);

  await page.getByRole('menuitemradio', { name: label.dark, exact: true }).click();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
  await expect(menu).toHaveCount(0);
  await expect(trigger).toBeFocused();
}

for (const language of ['en', 'ar'] as const) {
  test(`landing theme button is compact and its popover stays on screen (${language})`, async ({ page }) => {
    await seed(page, language, false);
    await page.goto('/');
    await expectCompactAndAnchored(page, language);
  });

  test(`dashboard theme button is compact, visible in the top bar and stays on screen (${language})`, async ({ page }) => {
    await seed(page, language, true);
    await page.goto('/app');
    await expect(page.locator('.app-topbar').getByRole('button', { name: text[language].button, exact: true })).toBeVisible();
    // No duplicate selector inside the account menu.
    await page.locator('.app-account > summary').click();
    await expect(page.locator('.app-account-panel').getByRole('combobox')).toHaveCount(0);
    await page.locator('.app-account > summary').click();
    await expectCompactAndAnchored(page, language);
  });
}
