import React, {useEffect, useState, useContext} from 'react';
import {useNavigate, useLocation, useParams} from 'react-router-dom';
import {Box, Typography, Button, CircularProgress, Alert} from '@mui/material';
import {AuthContext} from '../contexts/AuthContext';
import {createBooking} from '../services/bookingService';

const BookingConfirmation = () => {
  const {slot_id} = useParams();            // snake_case as spec
  const navigate = useNavigate();
  const location = useLocation();

  const {token} = useContext(AuthContext);

  const [slot, setSlot] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(false);

  // reconcile camelCase state & snake_case API fields
  const snakeToCamel = (s) => ({
    id: s.id,
    officeId: s.office_id,
    date: s.date,
    startTime: s.start_time,
    endTime: s.end_time,
    booked: s.booked
  });

  useEffect(() => {
    if (location.state && location.state.slot) {
      // came from SlotSelector
      setSlot(snakeToCamel(location.state.slot));
      return;
    }
    // no router state -> fetch slot
    const fetchSlot = async () => {
      try {
        const res = await fetch(
          `${import.meta.env.VITE_API_URL || 'http://localhost:8000'}/api/slots`
        );
        const slots = await res.json(); // snake_case array
        const found = slots.find(s => s.id === parseInt(slot_id));
        if (!found) throw new Error('Slot not found');
        setSlot(snakeToCamel(found));
      } catch (e) {
        setError('Failed to load slot');
      }
    };
    fetchSlot();
  }, [slot_id, location.state]);

  const handleConfirm = async () => {
    setLoading(true);
    setError(null);
    const res = await createBooking(token, slot.id);
    if (res.error) {
      if (res.status === 409) setError('This slot is already booked');
      else if (res.status === 404) setError('Slot not found');
      else setError('Internal server error');
    } else {
      setSuccess(true);
      setTimeout(() => navigate('/my-bookings'), 1000);
    }
    setLoading(false);
  };

  if (!slot && !error) return <CircularProgress />;
  if (success)
    return (
      <Alert severity="success" sx={{maxWidth: 500, mx: 'auto', mt: 4}}>
        Booking confirmed!
      </Alert>
    );

  return (
    <Box sx={{maxWidth: 600, mx: 'auto', mt: 4, px: 2}}>
      <Typography variant="h4" gutterBottom>
        Confirm Your Appointment
      </Typography>
      <Typography variant="body1" gutterBottom>
        Office&nbsp;{slot?.officeId} on {slot?.date}
      </Typography>
      <Typography variant="body1" gutterBottom>
        {slot?.startTime} - {slot?.endTime}
      </Typography>

      {error && (
        <Alert severity="error" sx={{mb: 2}}>
          {error}
        </Alert>
      )}

      <Button
        variant="contained"
        color="primary"
        onClick={handleConfirm}
        disabled={loading || slot?.booked || success}
      >
        {loading ? <CircularProgress size={24} /> : 'Confirm & Book'}
      </Button>
    </Box>
  );
};

export default BookingConfirmation;
