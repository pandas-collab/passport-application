import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';

interface BookingConfirmationProps {
  slot: {
    id: number;
    date: string;
    start_time: string;
    end_time: string;
    office_id: number;
  };
  onSuccess: () => void;
  onCancel: () => void;
}

const BookingConfirmation: React.FC<BookingConfirmationProps> = ({
  slot,
  onSuccess,
  onCancel
}) => {
  const { token } = useAuth();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

  const handleConfirm = async () => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_URL}/api/bookings/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({ slot_id: slot.id })
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Booking failed');
      }

      const bookingData = await response.json();
      console.log('Booking confirmed:', bookingData);
      onSuccess();
      
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="booking-confirmation">
      <h3>Confirm Booking</h3>
      <p>Office: {slot.office_id}</p>
      <p>Date: {slot.date}</p>
      <p>Time: {slot.start_time} - {slot.end_time}</p>
      
      {error && <div style={{ color: 'red', margin: '10px 0' }}>{error}</div>}
      
      <button onClick={handleConfirm} disabled={loading} style={{ marginRight: '10px' }}>
        {loading ? 'Booking...' : 'Confirm'}
      </button>
      <button onClick={onCancel} disabled={loading}>Cancel</button>
    </div>
  );
};

export default BookingConfirmation;
