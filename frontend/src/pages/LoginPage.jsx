import { useState } from 'react'

function LoginPage(){
    const [passwordVisible, setPasswordVisible] = useState(false)

    return (
        <div id="app">
            <div className="login">
                <div className="lwrap">
                    <form className="lcard glass" id="loginForm" noValidate>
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
                        <label className="fl" htmlFor="email">
                            Email
                        </label>
                        <div className="in">
                            <input id="email" type="email" autoComplete="username" defaultValue="admin@sedin.example"/>
                        </div>
                        <label className="fl" htmlFor="pw">
                            Password
                        </label>
                        <div className="in">
                            <input
                                id="pw"
                                type={passwordVisible ? 'text' : 'password'}
                                autoComplete="current-password"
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
                        <button className="btn dark" type="submit">
                            Sign In &nbsp;→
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
        </div>
    )
}
export default LoginPage;



