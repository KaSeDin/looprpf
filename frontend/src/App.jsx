import { useEffect, useState } from 'react'
import { getHealth } from './api.jsx'
import InternalServerErrorPage from './pages/InternalServerErrorPage.jsx'
import NotFoundPage from './pages/NotFoundPage.jsx'

function HealthStatusPage() {
  const [result, setResult] = useState('Loading...')

  useEffect(() => {
    let active = true

    getHealth()
      .then((data) => {
        if (active) setResult(JSON.stringify(data))
      })
      .catch((error) => {
        if (active) setResult(error.message)
      })

    return () => {
      active = false
    }
  }, [])

  return result
}

function App() {
  const path = window.location.pathname

  if (path === '/500') return <InternalServerErrorPage />
  if (path !== '/' && path !== '/404') return <NotFoundPage />
  if (path === '/404') return <NotFoundPage />

  return <HealthStatusPage />
}

export default App
