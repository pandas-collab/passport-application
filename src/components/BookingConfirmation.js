import React, { useState } from 'react';
import axios from 'axios';

const BookingConfirmation = ({ selectedSlot, onBookingComplete, onCancel }) => {
    const [formData, setFormData] = useState({
        client_name: '',
        client_email: '',
        client_phone: '',
    });
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError(null);

        try {
            const bookingData = {
                ...selectedSlot,
                ...formData,
                service_type: 'Consultation',
                duration_minutes: 60
            };
            
            await axios.post(`${process.env.REACT_APP_API_URL}/api/bookings`, bookingData);
            onBookingComplete();
        } catch (err) {
            setError(err.response?.data?.detail || 'Booking failed');
        } finally {
            setLoading(false);
        }
    };

    const handleChange = (e) => {
        setFormData(prev => ({
            ...prev,
            [e.target.name]: e.target.value
        }));
    };

    return (
        <div className="booking-confirmation">
            <h2>Confirm Booking</h2>
            <p>Selected slot: {selectedSlot.date} at {selectedSlot.time_slot}</p>
            
            {error && <p className="error">{error}</p>}
            
            <form onSubmit={handleSubmit}>
                <input
                    type="text"
                    name="client_name"
                    placeholder="Your Name"
                    value={formData.client_name}
                    onChange={handleChange}
                    required
                />
                <input
                    type="email"
                    name="client_email"
                    placeholder="Your Email"
                    value={formData.client_email}
                    onChange={handleChange}
                    required
                />
                <input
                    type="tel"
                    name="client_phone"
                    placeholder="Your Phone"
                    value={formData.client_phone}
                    onChange={handleChange}
                />
                <button type="submit" disabled={loading}>
                    {loading ? 'Processing...' : 'Confirm Booking'}
                </button>
                <button type="button" onClick={onCancel}>Cancel</button>
            </form>
        </div>
    );
};

export default BookingConfirmation;
