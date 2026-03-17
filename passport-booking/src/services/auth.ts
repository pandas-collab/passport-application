import axios from './config';

export const login = async (email: string, password: string) => {
  const response = await axios.post('/api/sessions', {
    email,
    password,
  });
  return response.data;
};

export const getToken = () => {
  return localStorage.getItem('token');
};

export const logout = () => {
  localStorage.removeItem('token');
};
