import React, { useState } from 'react';
import { Formik, Form, Field, ErrorMessage } from 'formik';
import * as yup from 'yup';

// Validation schema matching server validation (username, email, password)
const registrationSchema = yup.object().shape({
  username: yup
    .string()
    .min(3, 'Username must be at least 3 characters')
    .max(32, 'Username must be at most 32 characters')
    .matches(/^[a-zA-Z0-9_-]+$/, 'Only letters, numbers, underscores, and hyphens allowed')
    .required('Username is required'),
  email: yup
    .string()
    .email('Invalid email address')
    .max(254, 'Email must be at most 254 characters')
    .required('Email is required'),
  password: yup
    .string()
    .min(6, 'Password must be at least 6 characters')
    .required('Password is required'),
});

// Base API URL resolution (VITE_API_BASE_URL fallback to localhost:8000)
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const RegistrationForm = () => {
  // Track server-global errors (using detail key from spec)
  const [serverError, setServerError] = useState(null);
  const [success, setSuccess] = useState(false);

  // Reset server error on field focus
  const handleFocus = () => setServerError(null);

  // On form submission
  const handleSubmit = async (values, { setSubmitting, resetForm }) => {
    setServerError(null);
    setSuccess(false);

    try {
      const res = await fetch(`${API_BASE_URL}/api/register`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          username: values.username.trim(),
          email: values.email.trim().toLowerCase(),
          password: values.password,
        }),
      });

      if (!res.ok) {
        // Parse server error under `detail` key
        const errorBody = await res.json().catch(() => ({}));
        setServerError(errorBody.detail || `Registration failed (${res.status})`);
        return;
      }

      const data = await res.json();
      setSuccess(true);
      resetForm();
      // TODO: optionally redirect or auto-login
    } catch (err) {
      setServerError('Network error. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div style={{ maxWidth: 420, margin: '40px auto', padding: 24, border: '1px solid #ddd' }}>
      <h2>Create account</h2>

      {success && (
        <div style={{ color: 'green', marginBottom: 16 }}>
          Registration successful! You can now log in.
        </div>
      )}

      <Formik
        initialValues={{ username: '', email: '', password: '' }}
        validationSchema={registrationSchema}
        onSubmit={handleSubmit}
      >
        {({ isSubmitting }) => (
          <Form>
            <div style={{ marginBottom: 16 }}>
              <label htmlFor="username" style={{ display: 'block', marginBottom: 4 }}>
                Username
              </label>
              <Field
                id="username"
                name="username"
                type="text"
                onFocus={handleFocus}
                style={{ width: '100%', padding: 8, boxSizing: 'border-box' }}
              />
              <ErrorMessage name="username">
                {(msg) => <div style={{ color: 'red', fontSize: 13 }}>{msg}</div>}
              </ErrorMessage>
            </div>

            <div style={{ marginBottom: 16 }}>
              <label htmlFor="email" style={{ display: 'block', marginBottom: 4 }}>
                Email
              </label>
              <Field
                id="email"
                name="email"
                type="email"
                onFocus={handleFocus}
                style={{ width: '100%', padding: 8, boxSizing: 'border-box' }}
              />
              <ErrorMessage name="email">
                {(msg) => <div style={{ color: 'red', fontSize: 13 }}>{msg}</div>}
              </ErrorMessage>
            </div>

            <div style={{ marginBottom: 16 }}>
              <label htmlFor="password" style={{ display: 'block', marginBottom: 4 }}>
                Password
              </label>
              <Field
                id="password"
                name="password"
                type="password"
                onFocus={handleFocus}
                style={{ width: '100%', padding: 8, boxSizing: 'border-box' }}
              />
              <ErrorMessage name="password">
                {(msg) => <div style={{ color: 'red', fontSize: 13 }}>{msg}</div>}
              </ErrorMessage>
            </div>

            {serverError && (
              <div style={{ color: 'red', marginBottom: 16, fontSize: 13 }}>{serverError}</div>
            )}

            <button
              type="submit"
              disabled={isSubmitting}
              style={{
                padding: '8px 16px',
                background: isSubmitting ? '#ccc' : '#1976d2',
                color: '#fff',
                border: 'none',
                cursor: isSubmitting ? 'not-allowed' : 'pointer',
              }}
            >
              {isSubmitting ? 'Registering...' : 'Register'}
            </button>
          </Form>
        )}
      </Formik>
    </div>
  );
};

export default RegistrationForm;
