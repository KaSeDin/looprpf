import { useEffect, useState } from 'react'
import './components/components.css'
import AppBackground from './components/AppBackground.jsx'
import NotFoundPage from './pages/NotFoundPage.jsx'
import { getRouteForPath } from './routes.jsx'

function App() {
  const [pathname, setPathname] = useState(window.location.pathname)

  useEffect(() => {
    function updatePathname() {
      setPathname(window.location.pathname)
    }

    window.addEventListener('popstate', updatePathname)
    return () => window.removeEventListener('popstate', updatePathname)
  }, [])

  const Page = getRouteForPath(pathname)?.component ?? NotFoundPage

  return (
    <AppBackground>
      <Page />
    </AppBackground>
  )
}

export default App
