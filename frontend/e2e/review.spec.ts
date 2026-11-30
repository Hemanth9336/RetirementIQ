import { expect, test } from '@playwright/test'

for (const width of [360, 768, 1440]) {
  test(`guest projection and comparison fit at ${width}px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 900 })
    await page.goto('/')
    await page.getByRole('button', { name: 'Run projection' }).click()
    await expect(page.getByText('₹5,89,49,977.83')).toBeVisible()
    await page.getByRole('button', { name: 'Run comparison' }).click()
    await expect(page.getByRole('heading', { name: 'Variant' })).toBeVisible()
    expect(await page.evaluate(() => ({
      overflowing: document.documentElement.scrollWidth > window.innerWidth,
      persisted: localStorage.length + sessionStorage.length,
    }))).toEqual({ overflowing: false, persisted: 0 })
  })
}

test('keyboard-only baseline and comparison', async ({ page }) => {
  await page.goto('/')
  await page.keyboard.press('Tab')
  await expect(page.getByRole('link', { name: 'Skip to calculator' })).toBeFocused()
  for (let i = 0; i < 14; i++) {
    if (await page.getByRole('button', { name: 'Run projection' }).evaluate(el => document.activeElement === el)) break
    await page.keyboard.press('Tab')
  }
  await expect(page.getByRole('button', { name: 'Run projection' })).toBeFocused()
  await page.keyboard.press('Enter')
  await expect(page.getByText('₹5,89,49,977.83')).toBeVisible()
  await page.keyboard.press('Tab')
  await expect(page.getByLabel('Input to change')).toBeFocused()
  await page.keyboard.press('Tab')
  await expect(page.getByRole('region', { name: 'Compare a change' }).getByLabel('New monthly contribution (₹)')).toBeFocused()
  await page.keyboard.press('Tab')
  await expect(page.getByRole('button', { name: 'Run comparison' })).toBeFocused()
  await page.keyboard.press('Enter')
  await expect(page.getByRole('heading', { name: 'Variant' })).toBeVisible()
})

test('failed request preserves entered values and retries', async ({ page }) => {
  await page.goto('/')
  await page.getByLabel('Current age (years)').fill('27')
  await page.route('**/api/v1/projections', route => route.fulfill({ status: 503 }))
  await page.getByRole('button', { name: 'Run projection' }).click()
  await expect(page.getByRole('alert')).toContainText('Try again')
  await expect(page.getByLabel('Current age (years)')).toHaveValue('27')
  await page.unroute('**/api/v1/projections')
  await page.getByRole('button', { name: 'Run projection' }).click()
  await expect(page.getByText('In 33 years', { exact: false })).toBeVisible()
})
