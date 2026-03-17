import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Login from './components/Authentication/Login';
import Register from './components/Authentication/Register';

function App() {
  return (
    <Router>
      <div className="App">
        <header className="App-header">
          <h1>Passport Booking Platform</h1>
        </header>
        <main>
          <Routes>
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            <Route path="/" element={<div>Welcome! <a href="/login">Login</a> or <a href="/register">Register</a></div>} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
