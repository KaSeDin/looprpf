import HomePage from './pages/HomePage.jsx'
import InternalServerErrorPage from './pages/InternalServerErrorPage.jsx'
import LoginPage from './pages/LoginPage.jsx'
import NotFoundPage from './pages/NotFoundPage.jsx'

export const APP_ROUTES = [
  { path: '/', component: LoginPage, isPublic: true },
  { path: '/404', component: NotFoundPage, isPublic: true },
  { path: '/500', component: InternalServerErrorPage, isPublic: true },
  { path: '/home', component: HomePage },
]

function normalizePath(pathname) {
  return pathname === '/' ? '/' : pathname.replace(/\/+$/, '') || '/'
}

export function getRouteForPath(pathname) {
  const normalizedPath = normalizePath(pathname)
  return APP_ROUTES.find((route) => route.path === normalizedPath)
}

export function isPublicRoute(pathname) {
  return getRouteForPath(pathname)?.isPublic === true
}
