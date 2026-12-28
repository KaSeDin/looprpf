const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
const MAX_PASSWORD_BYTES = 72

export function isValidEmail(email) {
  return (
    typeof email === 'string'
    && email.length <= 254
    && EMAIL_PATTERN.test(email.trim())
  )
}

export function isValidPassword(password) {
  return (
    typeof password === 'string'
    && password.length > 0
    && new TextEncoder().encode(password).byteLength <= MAX_PASSWORD_BYTES
  )
}
