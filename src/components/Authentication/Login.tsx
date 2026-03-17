import React, { useState } from 'react';

const Login: React.FC = () => {
  const [form, setForm] = useState({ identifier: '', password: '' });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await fetch('/api/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form),
    });
    if (res.ok) alert('Login successful');
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="text" placeholder="Email or Username" required onChange={e => setForm({...form, identifier: e.target.value})} />
      <input type="password" placeholder="Password" required onChange={e => setForm({...form, password: e.target.value})} />
      <button type="submit">Login</button>
    </form>
  );
};

export default Login;
