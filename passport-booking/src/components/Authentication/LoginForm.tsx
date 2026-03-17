import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { login } from '../services/auth';
import { AxiosError } from 'axios';

interface LoginFormProps {}

export const LoginForm: React.FC<LoginFormProps> = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    setError('');

    try {
      const response = await login(email, password);
      if (response.access_token) {
        // Store token in localStorage
        localStorage.setItem('token', response.access_token);
        navigate('/slots');
      }
    } catch (err) {
      const axiosError = err as AxiosError<{ detail: string }>;
      setError(axiosError.response?.data?.detail || 'Login failed');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="pf-login-container">
      <form className="pf-login-form" onSubmit={handleSubmit}>
        <h2 className="pf-login-title">Sign In</h2>
        
        {error && (
          <div className="pf-login-error" role="alert">
            {error}
          </div>
        )}

        <div className="pf-form-group">
          <label className="pf-form-label" htmlFor="email">
            Email
          </label>
          <input
            type="email"
            id="email"
            className="pf-form-input"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
        </div>

        <div className="pf-form-group">
          <label className="pf-form-label" htmlFor="password">
            Password
          </label>
          <input
            type="password"
            id="password"
            className="pf-form-input"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
        </div>

        <button 
          type="submit" 
          className="pf-login-button"
          disabled={isLoading}
        >
          {isLoading ? 'Signing in...' : 'Sign In'}
        </button>
      </form>
    </div>
  );
};
