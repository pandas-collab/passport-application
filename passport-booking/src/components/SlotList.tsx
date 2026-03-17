import React, { useEffect, useState } from 'react';
import { fetchSlots } from '../services/api';
import { Slot } from '../types/slot';

interface Props {
    date: string;
}

const SlotList: React.FC<Props> = ({ date }) => {
    const [slots, setSlots] = useState<Slot[]>([]);

    useEffect(() => {
        fetchSlots(date).then(setSlots);
    }, [date]);

    return (
        <div>
            <h2>Available Slots for {date}</h2>
            {slots.length === 0 && <p>No slots available.</p>}
            {slots.map(s => (
                <div key={s.id}>
                    {s.start_time} - {s.end_time} {s.booked ? '(BOOKED)' : ''}
                </div>
            ))}
        </div>
    );
};

export default SlotList;
