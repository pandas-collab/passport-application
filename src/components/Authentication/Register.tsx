import React, { useState } from 'react';

const Register: React.FC = () => {
  const [form, setForm] = useState({ username: '', email: '', password: '' });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await fetch('/api/register', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form),
    });
    if (res.ok) alert('Registration successful');
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="text" placeholder="Username" required onChange={e => setForm({...form, username: e.target.value})} />
      <input type="email" placeholder="Email" required onChange={e => setForm({...form, email: e.target.value})} />
      <input type="password" placeholder="Password" required onChange={e => setForm({...form, password: e.target.value})} />
      <button type="submit">Register</button>
    </form>
  );
};

export default Register;
