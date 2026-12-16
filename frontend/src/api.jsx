const API_BASE_URL = import.meta.env.VITE_API_BASE_URL

fetch(`${API_BASE_URL}/health`, { method: 'GET' })

export const API_ENDPOINTS = {
  health: {
    path: '/health',
    method: 'GET',
  },
}

export async function getHealth() {
  const endpoint = API_ENDPOINTS.health
  const response = await fetch(`${API_BASE_URL}${endpoint.path}`, { method: endpoint.method })

  if (!response.ok) {
    throw new Error(`GET ${endpoint.path} failed: ${response.status} ${response.statusText}`)
  }

  return response.json()
}
