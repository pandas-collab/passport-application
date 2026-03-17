import React, { useEffect, useState } from 'react';
import DatePicker from 'react-datepicker';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import 'react-datepicker/dist/react-datepicker.css';

const API_BASE_URL = process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000';

const SlotList = () => {
  const [slots, setSlots] = useState([]);
  const [selectedDate, setSelectedDate] = useState(new Date());
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const navigate = useNavigate();

  const fetchSlots = async (date) => {
    setLoading(true);
    setError(null);
    try {
      const response = await axios.get(`${API_BASE_URL}/api/slots`, {
        params: {
          date: date.toISOString().split('T')[0],
        },
      });
      setSlots(response.data);
    } catch (err) {
      setError('Failed to load slots');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchSlots(selectedDate);
  }, [selectedDate]);

  const handleSlotClick = (slot) => {
    if (!slot.booked) {
      navigate('/confirm', { state: { slot } });
    }
  };

  return (
    <div style={{ maxWidth: 800, margin: '50px auto', padding: '1rem' }}>
      <h1>Available Slots</h1>
      <div style={{ marginBottom: '1rem' }}>
        <label>Select Date: </label>
        <DatePicker
          selected={selectedDate}
          onChange={(date) => setSelectedDate(date)}
          dateFormat="yyyy-MM-dd"
          filterDate={(date) => date >= new Date()}
        />
      </div>

      {loading && <p>Loading slots...</p>}
      {error && <p style={{ color: 'red' }}>{error}</p>}

      <div>
        {slots.length === 0 && !loading && <p>No slots available for the selected date.</p>}
        {slots.map((slot) => (
          <div
            key={slot.id}
            onClick={() => handleSlotClick(slot)}
            style={{
              padding: '1rem',
              marginBottom: '0.5rem',
              border: '1px solid #ccc',
              borderRadius: 4,
              cursor: slot.booked ? 'not-allowed' : 'pointer',
              backgroundColor: slot.booked ? '#eee' : '#fff',
              opacity: slot.booked ? 0.6 : 1,
            }}
          >
            <strong>Office ID:</strong> {slot.office_id} <br />
            <strong>Time:</strong> {slot.start_time} - {slot.end_time} <br />
            <strong>Status:</strong> {slot.booked ? 'Booked' : 'Available'}
          </div>
        ))}
      </div>
    </div>
  );
};

export default SlotList;
