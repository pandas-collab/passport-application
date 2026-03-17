import React from 'react';
import {render, screen} from '@testing-library/react';
import {BrowserRouter, Route, Routes} from 'react-router-dom';
import {AuthProvider} from '../contexts/AuthContext';
import BookingConfirmation from './BookingConfirmation';

describe('BookingConfirmation', () => {
  it('shows loading when slot unspecified', () => {
    render(
      <AuthProvider>
        <BrowserRouter>
          <Routes>
            <Route
              path="/confirmation/:slot_id"
              element={<BookingConfirmation />}
            />
          </Routes>
        </BrowserRouter>
      </AuthProvider>
    );
    expect(screen.getByRole('progressbar')).toBeInTheDocument();
  });
});
