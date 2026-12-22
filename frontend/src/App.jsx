import { useEffect, useState } from 'react'
import './components/components.css'
import AppBackground from './components/AppBackground.jsx'
import {
  clearAuthTokens,
  getAccessToken,
  getCurrentUser,
  getRefreshToken,
  refreshAuthTokens,
} from './api.jsx'
import NotFoundPage from './pages/NotFoundPage.jsx'
import { getRouteForPath, isPublicRoute } from './routes.jsx'

function App() {
  const [pathname, setPathname] = useState(window.location.pathname)
  const [authorizedPath, setAuthorizedPath] = useState(null)

  useEffect(() => {
    function updatePathname() {
      setAuthorizedPath(null)
      setPathname(window.location.pathname)
    }

    window.addEventListener('popstate', updatePathname)
    return () => window.removeEventListener('popstate', updatePathname)
  }, [])

  useEffect(() => {
    const isLoginPath = pathname === '/'

    if (isPublicRoute(pathname) && !isLoginPath) {
      setAuthorizedPath(null)
      return
    }

    let isCurrentRoute = true
    setAuthorizedPath(null)

    function redirectToLogin() {
      clearAuthTokens()
      window.history.replaceState({}, '', '/')
      setAuthorizedPath(null)
      setPathname('/')
    }

    async function verifyAccess() {
      if (!getAccessToken() && !getRefreshToken()) {
        if (!isLoginPath) redirectToLogin()
        return
      }

      try {
        let response = await getCurrentUser()

        if (!isCurrentRoute) return

        if (response.status !== 200) {
          await refreshAuthTokens()
          if (!isCurrentRoute) return

          response = await getCurrentUser()
          if (!isCurrentRoute) return
        }

        if (response.status !== 200) {
          redirectToLogin()
          return
        }

        if (isLoginPath) {
          window.history.replaceState({}, '', '/home')
          setPathname('/home')
          return
        }

        setAuthorizedPath(pathname)
      } catch {
        if (isCurrentRoute) {
          redirectToLogin()
        }
      }
    }

    verifyAccess()
    return () => {
      isCurrentRoute = false
    }
  }, [pathname])

  const Page = getRouteForPath(pathname)?.component ?? NotFoundPage
  const canRenderPage = isPublicRoute(pathname) || authorizedPath === pathname

  return (
    <AppBackground>
      <div id="app">

      {canRenderPage && <Page />}
      </div>
    </AppBackground>
  )
}

export default App
