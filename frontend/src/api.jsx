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
  refreshTokens: {
    path: '/api/auth/refresh',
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

  window.localStorage.setItem(ACCESS_TOKEN_KEY, accessToken)
  window.localStorage.setItem(REFRESH_TOKEN_KEY, refreshToken)
}

export function getAccessToken() {
  return window.localStorage.getItem(ACCESS_TOKEN_KEY)
}

export function getRefreshToken() {
  return window.localStorage.getItem(REFRESH_TOKEN_KEY)
}

export function clearAuthTokens() {
  window.localStorage.removeItem(ACCESS_TOKEN_KEY)
  window.localStorage.removeItem(REFRESH_TOKEN_KEY)
}

export function logout() {
  clearAuthTokens()
  window.location.replace('/')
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

export async function refreshAuthTokens() {
  const endpoint = API_ENDPOINTS.refreshTokens
  const response = await fetch(`${API_BASE_URL}${endpoint.path}`, {
    method: endpoint.method,
    headers: getRefreshAuthHeaders(),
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
