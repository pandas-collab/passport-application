import React from 'react';
import { LoginForm } from './components/Authentication/Login';
import { RegistrationForm } from './components/Authentication/Register';
import './styles/index.css';

function App() {
  const handleLogin = (token: string) => {
    console.log('Logged in with token:', token);
  };

  const handleRegister = () => {
    console.log('Registration successful');
  };

  return (
    <div className="App">
      <h1>Passport Booking</h1>
      <RegistrationForm onRegisterSuccess={handleRegister} />
      <hr style={{ margin: '2rem 0' }} />
      <LoginForm onLoginSuccess={handleLogin} />
    </div>
  );
}

export default App;
