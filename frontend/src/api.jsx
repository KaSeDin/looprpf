export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? ''

export const API_ENDPOINTS = {
  health: {
    path: '/health',
    method: 'GET',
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

export function getRefreshAuthHeaders() {
  const refreshToken = getRefreshToken()
  return refreshToken ? { Authorization: `Bearer ${refreshToken}` } : {}
}
