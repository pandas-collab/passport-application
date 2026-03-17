import React, { useEffect, useState } from 'react';
import { LocalizationProvider, DatePicker } from '@mui/x-date-pickers';
import { AdapterDateFns } from '@mui/x-date-pickers/AdapterDateFns';
import { format } from 'date-fns';
import { slotService } from '../services/slotService';
import { bookingService } from '../services/bookingService';
import { BookingDialog } from '../components/BookingDialog';
import '../styles/slots.css';

interface Slot {
  id: number;
  office_id: number;
  date: string;
  start_time: string;
  end_time: string;
  booked: boolean;
}

export const SlotsPage: React.FC = () => {
  const [selectedDate, setSelectedDate] = useState<Date>(new Date());
  const [slots, setSlots] = useState<Slot[]>([]);
  const [loading, setLoading] = useState(false);
  const [bookingSlot, setBookingSlot] = useState<Slot | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchSlots();
  }, [selectedDate]);

  const fetchSlots = async () => {
    setLoading(true);
    try {
      const dateStr = format(selectedDate, 'yyyy-MM-dd');
      const data = await slotService.getSlots({ date: dateStr });
      setSlots(data);
    } catch (err) {
      setError('Failed to load slots');
    } finally {
      setLoading(false);
    }
  };

  const handleBookSlot = async () => {
    if (!bookingSlot) return;
    try {
      await bookingService.bookSlot({ slot_id: bookingSlot.id });
      setBookingSlot(null);
      fetchSlots();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Booking failed');
    }
  };

  return (
    <LocalizationProvider dateAdapter={AdapterDateFns}>
      <div className="slots-container">
        <h2>Book a Slot</h2>
        <DatePicker
          label="Select Date"
          value={selectedDate}
          onChange={(newValue) => newValue && setSelectedDate(newValue)}
          renderInput={(params) => <input {...params} />}
        />
        
        {loading ? (
          <div>Loading slots...</div>
        ) : (
          <div className="slots-grid">
            {slots.map((slot) => (
              <div
                key={slot.id}
                className={`slot-card ${slot.booked ? 'booked' : ''}`}
                onClick={() => !slot.booked && setBookingSlot(slot)}
              >
                <div>{slot.start_time} - {slot.end_time}</div>
                {slot.booked && <div className="booked-label">Booked</div>}
              </div>
            ))}
          </div>
        )}

        {error && <div className="error">{error}</div>}

        <BookingDialog
          open={Boolean(bookingSlot)}
          slot={bookingSlot}
          onClose={() => setBookingSlot(null)}
          onConfirm={handleBookSlot}
        />
      </div>
    </LocalizationProvider>
  );
};
