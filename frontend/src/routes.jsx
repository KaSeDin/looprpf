import InternalServerErrorPage from './pages/InternalServerErrorPage.jsx'
import LoginPage from './pages/LoginPage.jsx'
import NotFoundPage from './pages/NotFoundPage.jsx'

export const APP_ROUTES = [
  { path: '/', component: LoginPage },
  { path: '/404', component: NotFoundPage },
  { path: '/500', component: InternalServerErrorPage },
]

export function getRouteForPath(pathname) {
  const normalizedPath = pathname === '/' ? '/' : pathname.replace(/\/+$/, '') || '/'
  return APP_ROUTES.find((route) => route.path === normalizedPath)
}
