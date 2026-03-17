import React, { useState, createContext, useContext } from 'react';
import { Formik, Form, Field } from 'formik';
import * as Yup from 'yup';
import axios from 'axios';
import styles from './LoginForm.module.css';

// Create Auth Context
const AuthContext = createContext();

// Prepare axios instance with base URL
const api = axios.create({
  baseURL: process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000'
});

// Yup validation schema for login form
const loginSchema = Yup.object({
  identifier: Yup.string()
    .required('Email or Username is required'),
  password: Yup.string()
    .required('Password is required')
});

const LoginForm = () => {
  const [auth, setAuth] = useContext(AuthContext) || useState(null);

  return (
    <AuthContext.Provider value={[auth, setAuth]}>
      <div className={styles.formWrapper}>
        <h2>Login</h2>
        <Formik
          initialValues={{ identifier: '', password: '' }}
          validationSchema={loginSchema}
          onSubmit={async (values, { setSubmitting, setErrors }) => {
            try {
              const response = await api.post('/api/login', {
                identifier: values.identifier,
                password: values.password
              });
              setAuth(response.data);
              console.log('Logged in:', response.data);
            } catch (error) {
              let errorMsg = 'Login failed';
              if (error.response && error.response.data && error.response.data.detail) {
                errorMsg = error.response.data.detail;
              }
              setErrors({ general: errorMsg });
            } finally {
              setSubmitting(false);
            }
          }}
        >
          {({ errors, touched, isSubmitting }) => (
            <Form className={styles.form}>
              <div className={styles.field}>
                <label htmlFor="identifier">Email or Username</label>
                <Field
                  name="identifier"
                  type="text"
                  className={styles.input}
                />
                {errors.identifier && touched.identifier && (
                  <div className={styles.error}>{errors.identifier}</div>
                )}
              </div>

              <div className={styles.field}>
                <label htmlFor="password">Password</label>
                <Field
                  name="password"
                  type="password"
                  className={styles.input}
                />
                {errors.password && touched.password && (
                  <div className={styles.error}>{errors.password}</div>
                )}
              </div>

              {errors.general && (
                <div className={styles.error}>{errors.general}</div>
              )}

              <button type="submit" disabled={isSubmitting} className={styles.button}>
                {isSubmitting ? 'Logging in...' : 'Login'}
              </button>
            </Form>
          )}
        </Formik>
      </div>
    </AuthContext.Provider>
  );
};

export default LoginForm;
