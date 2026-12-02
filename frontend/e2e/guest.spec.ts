import { test, expect } from '@playwright/test'

test('guest projection and comparison at 360px', async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 800 })
  await page.goto('/')
  await expect(page.getByText('Educational preview.', { exact: true })).toBeVisible()
  await expect(page.getByText('Independently verify assumptions', { exact: false })).toBeVisible()
  await page.keyboard.press('Tab')
  await expect(page.getByRole('link', { name: 'Skip to calculator' })).toBeFocused()
  await page.getByRole('button', { name: 'Run projection' }).click()
  await expect(page.getByText('₹5,89,49,977.83')).toBeVisible()
  await page.getByLabel('Input to change').selectOption('retirement_age_years')
  await page.getByLabel('New retirement age (years)').fill('61')
  await page.getByRole('button', { name: 'Run comparison' }).click()
  await expect(page.getByText('Different retirement ages.', { exact: false })).toBeVisible()
  expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(360)
})
