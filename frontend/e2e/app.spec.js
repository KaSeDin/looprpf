import { randomUUID } from 'node:crypto'
import { expect, test } from '@playwright/test'

test('health status and error pages are reachable', async ({ page }) => {
  await page.goto('/health')
  await expect(page.getByText('{"status":"ok"}', { exact: true }))
})

test('protecting app by navigating to login page',async({page}) => {
  await page.goto(`/random-${randomUUID()}`)
  await expect(page).toHaveURL(/\/$/)
  await expect(
    page.getByRole('heading', { name: 'Sign in to Signal78' }),
  ).toBeVisible()
  await page.goto('/home')
  await expect(page).toHaveURL(/\/$/)
  await expect(
    page.getByRole('heading', { name: 'Sign in to Signal78' }),
  ).toBeVisible()
})

test('login page error fields',async({page})=>{
  await page.goto('/')
  const email=page.getByLabel('Email')
  await email.clear()
  await email.fill('kathir2004201@gmail.com')
  const password = page.getByTestId('login-password')
  const signin=page.getByRole('button',{name: /Sign In/})
  const error=page.getByTestId('login-error')

  await password.fill(randomUUID())
  await signin.click()
  await expect(signin).toBeEnabled()
  await expect(error).toHaveText('Enter your email and password.')

  await password.fill('ab')
  await signin.click()
  await expect(signin).toBeEnabled()
  await expect(error).toHaveText('Enter your email and password.')
})

test('login rejects invalid email and password before calling the API', async ({ page }) => {
  let loginRequests = 0
  await page.route('**/api/auth/login', async (route) => {
    loginRequests += 1
    await route.fulfill({ status: 401, json: { detail: 'Invalid credentials' } })
  })

  await page.goto('/')
  const email = page.getByLabel('Email')
  const password = page.getByTestId('login-password')
  const signin = page.getByRole('button', { name: /Sign In/ })
  const error = page.getByTestId('login-error')

  await email.fill('not-an-email')
  await password.fill('valid-pass')
  await signin.click()
  await expect(error).toHaveText('Enter your email and password.')
  expect(loginRequests).toBe(0)

  await email.fill('valid@example.com')
  await password.fill('a'.repeat(73))
  await signin.click()
  await expect(error).toHaveText('Enter your email and password.')
  expect(loginRequests).toBe(0)
})

test('login page to homepage and logout',async({page})=>{
  
  await page.goto('/')
  const email=page.getByLabel('Email')
  await email.clear()
  await email.fill('kathir2004201@gmail.com')
  const password = page.getByTestId('login-password')
  const signin=page.getByRole('button',{name: /Sign In/})

  await password.fill('kathiravan')
  await signin.click()
  await expect(page).toHaveURL(/\/home$/)
  
  await expect(page.getByTestId('home-navbar')).toBeVisible()

  await page.goto('/')
  await expect(page).toHaveURL(/\/home$/)

  const nav = page.getByTestId('home-navbar')
  await expect(nav.getByTestId('navbar-items')).toHaveText([
    'RFPs',
    'Brain',
    'Files',
    'Agents',
  ])
  
  await expect(page.getByTestId('home-heading')).toBeVisible()
  await expect(
    page.getByText('Summit Health — Patient Engagement Campaign'),
  ).toBeVisible()


  for (const section of ['Brain', 'Files', 'Agents']) {
    await nav.getByRole('link', { name: section, exact: true }).click()
    await expect(
      page.getByRole('heading', { name: 'Coming soon' }),
    ).toBeVisible()
    await expect(
      page.getByText(`The ${section} section is coming soon.`, { exact: true }),
    ).toBeVisible()
  }
  await page.goto('/home')
  await page.getByTestId('new-rfp-home').click()
  await expect(
    page.getByRole('heading', { name: 'Coming soon' }),
  ).toBeVisible()
  await expect(
    page.getByText('The New RFP section is coming soon.', { exact: true }),
  ).toBeVisible()

  const logout=page.getByTestId('logout-btn')
  await logout.click()
  await expect(page).toHaveURL(/\/$/)
})


