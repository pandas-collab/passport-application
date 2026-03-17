import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import Register from './Register';
import axios from 'axios';
import { MemoryRouter, useNavigate } from 'react-router-dom';

jest.mock('axios');
jest.mock('react-router-dom');

describe('Register Component', () => {
  let mockNavigate;

  beforeEach(() => {
    mockNavigate = jest.fn();
    useNavigate.mockImplementation(() => mockNavigate);
  });

  afterEach(() => {
    jest.clearAllMocks();
  });

  test('renders registration form', () => {
    render(
      <MemoryRouter>
        <Register />
      </MemoryRouter>
    );
    
    expect(screen.getByText(/create your passport booking account/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/username/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/email address/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/password/i)).toBeInTheDocument();
    expect(screen.getByText(/create account/i)).toBeInTheDocument();
  });

  test('submits valid form successfully', async () => {
    axios.post.mockResolvedValueOnce({
      status: 201,
      data: { id: 1, username: 'testuser', email: 'test@example.com' }
    });

    render(
      <MemoryRouter>
        <Register />
      </MemoryRouter>
    );

    await userEvent.type(screen.getByLabelText(/username/i), 'testuser');
    await userEvent.type(screen.getByLabelText(/email address/i), 'test@example.com');
    await userEvent.type(screen.getByLabelText(/password/i), 'password123');
    await userEvent.click(screen.getByText(/create account/i));

    await waitFor(() => {
      expect(axios.post).toHaveBeenCalledWith('/api/register', {
        username: 'testuser',
        email: 'test@example.com',
        password: 'password123'
      });
      expect(mockNavigate).toHaveBeenCalledWith('/login');
    });
  });

  test('displays error message on server validation error', async () => {
    axios.post.mockRejectedValueOnce({
      response: {
        status: 400,
        data: { detail: 'Username already taken' }
      }
    });

    render(
      <MemoryRouter>
        <Register />
      </MemoryRouter>
    );

    await userEvent.type(screen.getByLabelText(/username/i), 'existinguser');
    await userEvent.type(screen.getByLabelText(/email address/i), 'user@example.com');
    await userEvent.type(screen.getByLabelText(/password/i), 'password123');
    await userEvent.click(screen.getByText(/create account/i));

    await waitFor(() => {
      expect(screen.getByText('Username already taken')).toBeInTheDocument();
    });
  });

  test('validates username field requirements', async () => {
    render(
      <MemoryRouter>
        <Register />
      </MemoryRouter>
    );

    const usernameInput = screen.getByLabelText(/username/i);
    
    // Test required validation
    const form = screen.getByRole('form');
    expect(form).toBeInTheDocument();
    
    usernameInput.focus();
    usernameInput.blur();
    
    await waitFor(() => {
      expect(screen.getByText('Username is required')).toBeInTheDocument();
    });

    // Test min length
    await userEvent.clear(usernameInput);
    await userEvent.type(usernameInput, 'ab');
    await waitFor(() => {
      expect(screen.getByText('Username must be at least 3 characters')).toBeInTheDocument();
    });

    // Test invalid characters
    await userEvent.clear(usernameInput);
    await userEvent.type(usernameInput, '@user!');
    await waitFor(() => {
      expect(screen.getByText('Username can only contain letters, numbers, dashes, and underscores')).toBeInTheDocument();
    });
  });
});
