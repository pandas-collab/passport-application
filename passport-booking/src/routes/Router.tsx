import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import BookingPage from '../pages/BookingPage';

const Router: React.FC = () => (
    <BrowserRouter>
        <Routes>
            <Route path="/bookings" element={<BookingPage />} />
        </Routes>
    </BrowserRouter>
);

export default Router;
