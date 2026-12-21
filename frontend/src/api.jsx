export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? ''

export const API_ENDPOINTS = {
  health: {
    path: '/health',
    method: 'GET',
  },
  currentUser: {
    path: '/api/auth/me',
    method: 'GET',
  },
  loginUser: {
    path: '/api/auth/login',
    method: 'POST',
  },
}

const ACCESS_TOKEN_KEY = 'looprpf.accessToken'
const REFRESH_TOKEN_KEY = 'looprpf.refreshToken'

export function setAuthTokens({ accessToken, refreshToken }) {
  if (typeof accessToken !== 'string' || !accessToken.trim()) {
    throw new TypeError('accessToken must be a non-empty string')
  }
  if (typeof refreshToken !== 'string' || !refreshToken.trim()) {
    throw new TypeError('refreshToken must be a non-empty string')
  }

  window.sessionStorage.setItem(ACCESS_TOKEN_KEY, accessToken)
  window.sessionStorage.setItem(REFRESH_TOKEN_KEY, refreshToken)
}

export function getAccessToken() {
  return window.sessionStorage.getItem(ACCESS_TOKEN_KEY)
}

export function getRefreshToken() {
  return window.sessionStorage.getItem(REFRESH_TOKEN_KEY)
}

export function clearAuthTokens() {
  window.sessionStorage.removeItem(ACCESS_TOKEN_KEY)
  window.sessionStorage.removeItem(REFRESH_TOKEN_KEY)
}

export function getAuthHeaders() {
  const accessToken = getAccessToken()
  return accessToken ? { Authorization: `Bearer ${accessToken}` } : {}
}

export async function login(email, password) {
  const endpoint = API_ENDPOINTS.loginUser
  const response = await fetch(`${API_BASE_URL}${endpoint.path}`, {
    method: endpoint.method,
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  })

  if (!response.ok) {
    throw new Error(`${endpoint.method} ${endpoint.path} failed: ${response.status} ${response.statusText}`)
  }

  const tokens = await response.json()
  setAuthTokens({
    accessToken: tokens.accesstoken,
    refreshToken: tokens.refreshtoken,
  })

  return tokens
}

export function getCurrentUser() {
  const endpoint = API_ENDPOINTS.currentUser

  return fetch(`${API_BASE_URL}${endpoint.path}`, {
    method: endpoint.method,
    headers: getAuthHeaders(),
  })
}

export function getRefreshAuthHeaders() {
  const refreshToken = getRefreshToken()
  return refreshToken ? { Authorization: `Bearer ${refreshToken}` } : {}
}
