import React from 'react';
import { useLocation } from 'react-router-dom';

const BookingConfirmation = () => {
    const location = useLocation();
    const { booking } = location.state || {};

    return (
        <div className="booking-confirmation">
            <h1>Booking Confirmed</h1>
            {booking ? (
                <div>
                    <p>Your booking has been confirmed!</p>
                    <ul>
                        <li>Office: {booking.office_name || 'Passport Office'}</li>
                        <li>Date: {booking.date}</li>
                        <li>Time: {booking.start_time} - {booking.end_time}</li>
                        <li>Reference: {booking.booking_reference}</li>
                    </ul>
                </div>
            ) : (
                <p>No booking information available</p>
            )}
        </div>
    );
};

export default BookingConfirmation;
