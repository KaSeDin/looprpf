import { randomUUID } from 'node:crypto'
import { expect, test } from '@playwright/test'

test('health status and error pages are reachable', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByText('{"status":"ok"}', { exact: true })).toBeVisible()

  await page.goto(`/not-found-${randomUUID()}`)
  await expect(page.getByRole('heading', { name: '404' })).toBeVisible()

  await page.goto('/404')
  await expect(page.getByRole('heading', { name: '404' })).toBeVisible()

  await page.goto('/500')
  await expect(page.getByRole('heading', { name: '500' })).toBeVisible()
})
