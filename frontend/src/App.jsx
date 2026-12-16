import { useEffect, useState } from 'react'
import { getHealth } from './api.jsx'

function App() {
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

export default App
