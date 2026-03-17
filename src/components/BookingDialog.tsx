import React from 'react';

interface Slot {
  id: number;
  office_id: number;
  date: string;
  start_time: string;
  end_time: string;
  booked: boolean;
}

interface BookingDialogProps {
  open: boolean;
  slot: Slot | null;
  onClose: () => void;
  onConfirm: () => void;
}

export const BookingDialog: React.FC<BookingDialogProps> = ({
  open,
  slot,
  onClose,
  onConfirm,
}) => {
  if (!open || !slot) return null;

  return (
    <div className="booking-dialog-overlay">
      <div className="booking-dialog">
        <h3>Confirm Booking</h3>
        <p>Date: {slot.date}</p>
        <p>Time: {slot.start_time} - {slot.end_time}</p>
        <div>
          <button onClick={onConfirm}>Confirm</button>
          <button onClick={onClose}>Cancel</button>
        </div>
      </div>
    </div>
  );
};
