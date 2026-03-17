import React, { useState } from 'react';
import axios from 'axios';

export default function Register({ afterRegister }) {
  const [username, setUsername] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  const handle = async e => {
    e.preventDefault();
    try {
      const res = await axios.post(
        import.meta.env.VITE_API_BASE + '/api/register',
        { username, email, password }
      );
      afterRegister && afterRegister(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Registration failed');
    }
  };

  return (
    <form onSubmit={handle} className="space-y-4 max-w-sm">
      <input placeholder="Username" value={username}
        className="border p-2 w-full" required
        onChange={e => setUsername(e.target.value)} />
      <input placeholder="Email" type="email" value={email}
        className="border p-2 w-full" required
        onChange={e => setEmail(e.target.value)} />
      <input placeholder="Password" type="password" value={password}
        className="border p-2 w-full" required
        onChange={e => setPassword(e.target.value)} />
      <button className="bg-blue-600 text-white px-4 py-2">Register</button>
      {error && <div className="text-red-500 text-sm">{error}</div>}
    </form>
  );
}
