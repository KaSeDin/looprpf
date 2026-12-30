import { useState } from 'react'
import { login } from '../api.jsx'
import { isValidEmail, isValidPassword } from '../utils/validators.js'

function LoginPage(){
    const [passwordVisible, setPasswordVisible] = useState(false)
    const [loginError, setLoginError] = useState('')
    const [isSubmitting, setIsSubmitting] = useState(false)

    async function handleSubmit(event) {
        event.preventDefault()
        setLoginError('')
        setIsSubmitting(true)

        const formData = new FormData(event.currentTarget)
        const emailValue = formData.get('email')
        const passwordValue = formData.get('password')
        const email = typeof emailValue === 'string' ? emailValue.trim() : ''
        const password = typeof passwordValue === 'string' ? passwordValue : ''

        try {
            if (!isValidEmail(email) || !isValidPassword(password)) {
                setLoginError('invalid')
                return
            }

            await login(email, password)
            window.history.replaceState({}, '', '/home')
            window.dispatchEvent(new PopStateEvent('popstate'))
        } catch {
            setLoginError('Unable to sign in. Check your email and password and try again.')
        } finally {
            setIsSubmitting(false)
        }
    }

    return (
            <div className="login">
                <div className="lwrap">
                    <form className="lcard glass" id="loginForm" noValidate onSubmit={handleSubmit}>
                        <div className="llogo" aria-label="signal78">
                            s
                            <span className="li">
                                ı
                            </span>
                            gnal
                            <span className="n">
                                <span>
                                    78
                                </span>
                            </span>
                        </div>
                        <h1>
                            Sign in to Signal78
                        </h1>
                        {loginError && <div class="alert" role="alert" data-testid="login-error">
                            Enter your email and password.
                        </div>}
                        <label className="fl" htmlFor="email">
                            Email
                        </label>
                        <div className="in">
                            <input id="email" name="email" type="email" autoComplete="username" defaultValue="admin@sedin.example"/>
                        </div>
                        <label className="fl" htmlFor="pw">
                            Password
                        </label>
                        <div className="in">
                            <input
                                id="pw"
                                name="password"
                                type={passwordVisible ? 'text' : 'password'}
                                autoComplete="current-password"
                                data-testid="login-password"
                            />
                            <button
                                type="button"
                                className="eye"
                                id="togglePw"
                                aria-label={passwordVisible ? 'Hide password' : 'Show password'}
                                aria-pressed={passwordVisible}
                                onClick={() => setPasswordVisible((visible) => !visible)}
                            >
                                <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                                    <path d="M12 5C6.5 5 2.7 9 1.5 12c1.2 3 5 7 10.500 7s9.300-4 10.500-7C21.300 9 17.500 5 12 5zm0 11.500A4.500 4.500 0 1 1 12 7.500a4.500 4.500 0 0 1 0 9zm0-7a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5z"></path>
                                </svg>
                            </button>
                        </div>
                        <button className="btn dark" type="submit" disabled={isSubmitting}>
                            {isSubmitting ? 'Signing in…' : 'Sign In →'}
                        </button>
                    </form>
                <p
                    className="hint"
                    style={{
                        margin: '14px 0 0',
                        textAlign: 'center',
                        color: 'rgba(255,255,255,.85)',
                    }}
                >
                    Demo: password 
                    <b>
                        admin123
                    </b>
                    . Any other password shows the error state.
                </p>
                </div>
            </div>
    )
}
export default LoginPage;



