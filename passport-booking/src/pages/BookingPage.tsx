import React, { useState } from 'react';
import SlotList from '../components/SlotList';
import BookingDialog from '../components/BookingDialog';

const BookingPage: React.FC = () => {
    const [date, setDate] = useState('2024-05-27');
    const [selectedSlot, setSelectedSlot] = useState<number | null>(null);

    return (
        <div>
            <h1>Book Appointment</h1>
            <label>
                Date:
                <input type="date" value={date} onChange={e => setDate(e.target.value)} />
            </label>
            <SlotList date={date} />
            {selectedSlot && <BookingDialog slotId={selectedSlot} onClose={() => setSelectedSlot(null)} />}
        </div>
    );
};

export default BookingPage;
