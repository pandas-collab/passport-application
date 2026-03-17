import React, { useState } from 'react';
import { bookSlot } from '../services/api';

interface Props {
    slotId: number;
    onClose: () => void;
}

const BookingDialog: React.FC<Props> = ({ slotId, onClose }) => {
    const [loading, setLoading] = useState(false);

    const handleConfirm = async () => {
        setLoading(true);
        try {
            await bookSlot(slotId);
            alert('Slot booked!');
            onClose();
        } catch (e: any) {
            alert(e?.response?.data?.detail || 'Booking failed');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div style={{ border: '1px solid #ccc', padding: '1rem', marginTop: '1rem' }}>
            <h3>Confirm Booking</h3>
            <button onClick={handleConfirm} disabled={loading}>
                {loading ? 'Booking...' : 'Confirm'}
            </button>
            <button onClick={onClose} disabled={loading}>Cancel</button>
        </div>
    );
};

export default BookingDialog;
