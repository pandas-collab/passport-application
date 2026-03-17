import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Login from './components/Authentication/Login'
import Register from './components/Authentication/Register'

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
      </Routes>
    </BrowserRouter>
  )
}
