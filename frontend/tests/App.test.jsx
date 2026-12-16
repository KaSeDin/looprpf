import { cleanup, render, screen } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import App from '../src/App.jsx'
import { getHealth } from '../src/api.jsx'

vi.mock('../src/api.jsx', () => ({
  getHealth: vi.fn(),
}))

beforeEach(() => {
  vi.mocked(getHealth).mockResolvedValue({ status: 'ok' })
})

afterEach(() => {
  cleanup()
  window.history.replaceState({}, '', '/')
  vi.clearAllMocks()
})

function renderAtPath(path) {
  window.history.pushState({}, '', path)
  render(<App />)
}

describe('error pages', () => {
  it('renders the not found page at /404', () => {
    renderAtPath('/404')

    expect(screen.getByRole('heading', { name: '404' })).toBeTruthy()
    expect(screen.getByText('Page not found.')).toBeTruthy()
  })

  it('renders the not found page for unknown paths', () => {
    renderAtPath('/unknown')

    expect(screen.getByRole('heading', { name: '404' })).toBeTruthy()
  })

  it('renders the server error page at /500', () => {
    renderAtPath('/500')

    expect(screen.getByRole('heading', { name: '500' })).toBeTruthy()
    expect(screen.getByText('Something went wrong on our end.')).toBeTruthy()
  })
})
