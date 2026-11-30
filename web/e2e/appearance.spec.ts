import { createRequire } from 'node:module';
import { expect, test, type Page } from '@playwright/test';
import { testToken } from '../src/tests/authFixtures';
import { correctionHistoryFixture, historyPage } from '../src/tests/historyFixtures';
import { noteFixture, noteListFixture } from '../src/tests/noteFixtures';
import { activePlanFixture, suggestedPlanFixture } from '../src/tests/planFixtures';
import { recipientFixture } from '../src/tests/recipientFixtures';
import { summaryFixture } from '../src/tests/summaryFixtures';

const require = createRequire(import.meta.url);

async function inspect(page: Page) {
  if (await page.getByRole('dialog').count()) await expect(page.getByRole('dialog')).toBeVisible();
  else await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
  await expect(page.locator('.spinner')).toHaveCount(0);
  await page.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all(document.getAnimations().map((animation) => animation.finished.catch(() => {})));
  });
  await page.addScriptTag({ path: require.resolve('axe-core/axe.min.js') });
  const violations = await page.evaluate(async () => {
    const { violations } = await (window as unknown as Window & { axe: typeof import('axe-core') }).axe.run(document, {
      runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] },
    });
    return violations.map(({ id, nodes }) => ({ id, nodes: nodes.map(({ target, failureSummary }) => ({ target, failureSummary })) }));
  });
  expect(violations, page.url()).toEqual([]);
  expect(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth), page.url()).toBe(false);
}

async function serveSyntheticRecords(page: Page) {
  await page.route('**/api/**', async (route) => {
    const { pathname, searchParams } = new URL(route.request().url());
    if (pathname === '/api/recipients') return route.fulfill({ json: [recipientFixture] });
    if (pathname === `/api/recipients/${recipientFixture.id}`) return route.fulfill({ json: recipientFixture });
    if (pathname === '/api/notes') return route.fulfill({ json: historyPage([noteListFixture], 0, Number(searchParams.get('size') || 20)) });
    if (pathname.endsWith('/plans/active')) return route.fulfill({ json: activePlanFixture });
    if (pathname.endsWith('/plans/history')) return route.fulfill({ json: [suggestedPlanFixture, activePlanFixture] });
    if (pathname.endsWith('/corrections')) return route.fulfill({ json: correctionHistoryFixture() });
    if (pathname.endsWith('/addenda')) return route.fulfill({ json: [] });
    if (pathname === `/api/notes/${noteFixture.id}`) return route.fulfill({ json: noteFixture });
    if (pathname === '/api/summaries/byok') return route.fulfill({ json: summaryFixture() });
    return route.fulfill({ status: 404, json: { code: 'NOT_FOUND' } });
  });
}

// The shared compact theme button sits directly in the dashboard top bar; it opens
// a menu of three explicit choices (no account-menu detour, no native select).
const themeText = {
  en: { button: 'Appearance', light: 'Light', dark: 'Dark', system: 'System' },
  ar: { button: 'المظهر', light: 'فاتح', dark: 'داكن', system: 'النظام' },
} as const;
type ThemeChoice = 'light' | 'dark' | 'system';

async function openThemeMenu(page: Page, language: 'en' | 'ar') {
  await page.getByRole('button', { name: themeText[language].button, exact: true }).click();
  await expect(page.getByRole('menu')).toBeVisible();
}
async function chooseTheme(page: Page, language: 'en' | 'ar', choice: ThemeChoice) {
  await openThemeMenu(page, language);
  await page.getByRole('menuitemradio', { name: themeText[language][choice], exact: true }).click();
  await expect(page.getByRole('menu')).toHaveCount(0);
}
async function expectActiveTheme(page: Page, language: 'en' | 'ar', choice: ThemeChoice) {
  await openThemeMenu(page, language);
  await expect(page.getByRole('menuitemradio', { name: themeText[language][choice], exact: true })).toHaveAttribute('aria-checked', 'true');
  await page.keyboard.press('Escape');
  await expect(page.getByRole('menu')).toHaveCount(0);
}
async function serveEmptyWorkspace(page: Page) {
  await page.route('**/api/**', (route) => {
    const path = new URL(route.request().url()).pathname;
    if (path === '/api/recipients') return route.fulfill({ json: [] });
    if (path === '/api/notes') return route.fulfill({ json: { content: [], number: 0, size: 20, totalElements: 0, totalPages: 0, first: true, last: true } });
    return route.fulfill({ json: [] });
  });
}

for (const language of ['en', 'ar'] as const) {
  test(`appearance preference persists through navigation and reload (${language})`, async ({ page }) => {
    const ar = language === 'ar';
    await page.emulateMedia({ colorScheme: 'dark', reducedMotion: 'reduce' });
    await page.addInitScript(({ locale, token }) => {
      localStorage.setItem('caregiver-language', locale);
      sessionStorage.setItem('caregiver-auth-session-v1', JSON.stringify({ token, baseUrl: '' }));
    }, { locale: language, token: testToken() });
    await serveEmptyWorkspace(page);
    await page.goto('/app');
    await expectActiveTheme(page, language, 'system');
    await chooseTheme(page, language, 'light');
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
    expect(await page.locator('html').evaluate((element) => getComputedStyle(element).colorScheme)).toBe('light');
    // Navigate via the account panel's Settings link: the sidebar collapses
    // into a drawer on small screens, but the account panel is always reachable.
    await page.locator('.app-account > summary').click();
    await page.locator('.app-account-panel').getByRole('link', { name: ar ? 'الإعدادات' : 'Settings', exact: true }).click();
    await expectActiveTheme(page, language, 'light');
    await page.reload();
    await expectActiveTheme(page, language, 'light');
    expect(await page.evaluate(() => localStorage.getItem('caregiver-theme-mode'))).toBe('light');
    await chooseTheme(page, language, 'dark');
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
    await chooseTheme(page, language, 'system');
    await expect(page.locator('html')).toHaveAttribute('data-theme', 'system');
  });

  for (const mode of ['light', 'dark'] as const) {
    test(`all main screens remain readable and fit the viewport (${language}, ${mode})`, async ({ page }, info) => {
      test.skip(!['desktop', 'compact-mobile'].includes(info.project.name), 'The full screen audit covers desktop and 320px; existing workflows also cover tablet and mobile.');
      test.setTimeout(120_000);
      await page.emulateMedia({ reducedMotion: 'reduce' });
      await page.addInitScript(({ locale, theme }) => {
        localStorage.setItem('caregiver-language', locale);
        localStorage.setItem('caregiver-theme-mode', theme);
      }, { locale: language, theme: mode });
      const errors: string[] = [];
      page.on('pageerror', (error) => errors.push(error.message));
      for (const path of ['/', '/login', '/missing-page']) {
        await page.goto(path);
        await inspect(page);
        if (path === '/login') {
          await page.getByRole('button', { name: language === 'ar' ? 'تسجيل الدخول' : 'Sign in', exact: true }).click();
          await expect(page.locator('.field-error').first()).toBeVisible();
          await inspect(page);
        }
      }

      await page.addInitScript(() => {
        (window as unknown as { __E2E_BYOK_CREDENTIALS__?: unknown }).__E2E_BYOK_CREDENTIALS__ =
          { providerId: 'GEMINI', model: 'gemini-appearance', apiKey: 'synthetic-appearance-key' };
      });
      await serveSyntheticRecords(page);
      await page.evaluate((token) => sessionStorage.setItem('caregiver-auth-session-v1', JSON.stringify({ token, baseUrl: '' })), testToken());
      for (const path of [
        '/app?date=2026-10-18', '/app/recipients', '/app/recipients/new',
        `/app/recipients/${recipientFixture.id}`, `/app/recipients/${recipientFixture.id}/edit`,
        '/app/notes/new', `/app/notes/${noteFixture.id}`, `/app/notes/${noteFixture.id}/addenda/new`,
        '/app/notes?from=2026-10-01&to=2026-10-31',
        `/app/notes/plans?recipientId=${recipientFixture.id}`,
      ]) {
        await page.goto(path);
        await inspect(page);
        if (path === `/app/recipients/${recipientFixture.id}`) {
          await page.getByRole('button', { name: language === 'ar' ? 'أرشفة المستفيد' : 'Archive recipient', exact: true }).click();
          await expect(page.getByRole('dialog')).toBeVisible();
          await inspect(page);
          await page.getByRole('dialog').getByRole('button', { name: language === 'ar' ? 'إلغاء' : 'Cancel', exact: true }).click();
        }
        if (path.includes('/notes/plans')) {
          await page.locator('.plan-suggestions').getByRole('button', { name: language === 'ar' ? 'قبول الاقتراح' : 'Accept suggestion', exact: true }).click();
          await expect(page.locator('.plan-confirmation')).toBeVisible();
          await inspect(page);
        }
      }

      await page.goto('/app/notes/summary');
      await page.getByLabel(language === 'ar' ? 'المستفيد من الرعاية' : 'Care recipient', { exact: true }).selectOption(recipientFixture.id);
      await page.getByRole('button', { name: language === 'ar' ? 'إنشاء ملخص' : 'Generate summary', exact: true }).click();
      await expect(page.locator('.summary-safety')).toBeVisible();
      await inspect(page);
      expect(errors).toEqual([]);
    });
  }
}

test('system appearance follows live OS changes while explicit themes remain selected', async ({ page }) => {
  await page.emulateMedia({ colorScheme: 'light' });
  await page.addInitScript((token) => {
    localStorage.setItem('caregiver-language', 'en');
    sessionStorage.setItem('caregiver-auth-session-v1', JSON.stringify({ token, baseUrl: '' }));
  }, testToken());
  await serveEmptyWorkspace(page);
  await page.goto('/app');

  const root = page.locator('html');
  await expectActiveTheme(page, 'en', 'system');
  await expect(root).toHaveAttribute('data-theme', 'system');
  await expect.poll(() => root.evaluate((element) => getComputedStyle(element).colorScheme)).toBe('light');
  const consoleErrors: string[] = [];
  page.on('console', (message) => {
    if (message.type() === 'error') consoleErrors.push(message.text());
  });

  await page.emulateMedia({ colorScheme: 'dark' });
  await expect.poll(() => root.evaluate((element) => getComputedStyle(element).colorScheme)).toBe('dark');
  await expectActiveTheme(page, 'en', 'system');
  await expect(root).toHaveAttribute('data-theme', 'system');

  await page.emulateMedia({ colorScheme: 'light' });
  await expect.poll(() => root.evaluate((element) => getComputedStyle(element).colorScheme)).toBe('light');
  await expectActiveTheme(page, 'en', 'system');

  await chooseTheme(page, 'en', 'light');
  await page.emulateMedia({ colorScheme: 'dark' });
  await expect.poll(() => root.evaluate((element) => getComputedStyle(element).colorScheme)).toBe('light');
  await expectActiveTheme(page, 'en', 'light');

  await chooseTheme(page, 'en', 'dark');
  await page.emulateMedia({ colorScheme: 'light' });
  await expect.poll(() => root.evaluate((element) => getComputedStyle(element).colorScheme)).toBe('dark');
  await expectActiveTheme(page, 'en', 'dark');

  await chooseTheme(page, 'en', 'system');
  await expect.poll(() => root.evaluate((element) => getComputedStyle(element).colorScheme)).toBe('light');
  await page.emulateMedia({ colorScheme: 'dark' });
  await expect.poll(() => root.evaluate((element) => getComputedStyle(element).colorScheme)).toBe('dark');
  await expectActiveTheme(page, 'en', 'system');
  expect(await page.evaluate(() => localStorage.getItem('caregiver-theme-mode'))).toBe('system');
  expect(consoleErrors).toEqual([]);
});

for (const language of ['en', 'ar'] as const) {
  test(`theme preview stays isolated and responsive at 320px (${language})`, async ({ page }, info) => {
    test.skip(info.project.name !== 'compact-mobile', 'The preview layout check targets the 320px project.');

    const ar = language === 'ar';
    const labels = {
      settings: ar ? 'الإعدادات' : 'Settings',
      themeGroup: ar ? 'اختر نمط المظهر' : 'Choose a theme mode',
      system: ar ? 'النظام' : 'System',
      light: ar ? 'فاتح' : 'Light',
      dark: ar ? 'داكن' : 'Dark',
      previewTitle: ar ? 'معاينة المظهر' : 'Theme preview',
      action: ar ? 'إجراء أساسي' : 'Primary action',
      apply: ar ? 'تطبيق' : 'Apply',
      cancel: ar ? 'إلغاء' : 'Cancel',
    };

    await page.addInitScript(({ locale, token }) => {
      localStorage.setItem('caregiver-language', locale);
      localStorage.setItem('caregiver-theme-mode', 'dark');
      sessionStorage.setItem('caregiver-auth-session-v1', JSON.stringify({ token, baseUrl: '' }));
    }, { locale: language, token: testToken() });
    await page.route('**/api/**', (route) => route.fulfill({ status: 404, json: { code: 'NOT_FOUND' } }));
    await page.goto('/app/settings');

    await expect(page.getByRole('heading', { name: labels.settings, level: 1 })).toBeVisible();
    const modeGroup = page.getByRole('group', { name: labels.themeGroup });
    const previewFrame = page.frameLocator('[data-settings-theme-preview-entry] iframe');
    const root = page.locator('html');

    await expect(modeGroup.getByRole('radio')).toHaveCount(3);
    await expect(modeGroup.getByRole('radio', { name: labels.system })).toBeVisible();
    await expect(modeGroup.getByRole('radio', { name: labels.light })).toBeVisible();
    await expect(modeGroup.getByRole('radio', { name: labels.dark })).toBeVisible();
    await expect(page.getByTitle(labels.previewTitle)).toBeVisible();
    await expect(previewFrame.locator('html')).toHaveAttribute('data-theme', 'dark');

    const darkBackground = await previewFrame.locator('body').evaluate((element) => getComputedStyle(element).backgroundColor);
    await modeGroup.getByRole('radio', { name: labels.light }).click();
    await expect(previewFrame.locator('html')).toHaveAttribute('data-theme', 'light');
    const lightBackground = await previewFrame.locator('body').evaluate((element) => getComputedStyle(element).backgroundColor);

    expect(lightBackground).not.toBe(darkBackground);
    await expect(root).toHaveAttribute('data-theme', 'dark');
    expect(await page.evaluate(() => localStorage.getItem('caregiver-theme-mode'))).toBe('dark');

    const previewButton = previewFrame.getByRole('button', { name: labels.action });
    await expect(previewButton).toBeVisible();
    await previewButton.focus();
    await expect(previewButton).toHaveCSS('outline-style', 'solid');

    await page.getByRole('button', { name: labels.apply }).click();
    await expect(root).toHaveAttribute('data-theme', 'light');
    expect(await page.evaluate(() => localStorage.getItem('caregiver-theme-mode'))).toBe('light');

    await modeGroup.getByRole('radio', { name: labels.dark }).click();
    await page.getByRole('button', { name: labels.cancel }).click();
    await expect(modeGroup.getByRole('radio', { name: labels.light })).toBeChecked();
    await expect(root).toHaveAttribute('data-theme', 'light');
    expect(await page.evaluate(() => localStorage.getItem('caregiver-theme-mode'))).toBe('light');
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
  });
}
