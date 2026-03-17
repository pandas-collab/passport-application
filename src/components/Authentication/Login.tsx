import React from 'react'
import { Link } from 'react-router-dom'

export default function Login() {
  return (
    <div>
      <h2>Login</h2>
      <p><Link to="/forgot">Forgot Password?</Link></p>
    </div>
  )
}
