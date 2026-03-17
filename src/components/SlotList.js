import React, { useState, useEffect } from 'react';
import axios from 'axios';

const SlotList = ({ onSelectSlot }) => {
    const [slots, setSlots] = useState([]);
    const [selectedDate, setSelectedDate] = useState(new Date().toISOString().split('T')[0]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const fetchSlots = async () => {
        setLoading(true);
        setError(null);
        try {
            const response = await axios.get(`${process.env.REACT_APP_API_URL}/api/slots`, {
                params: { date_filter: selectedDate }
            });
            setSlots(response.data);
        } catch (err) {
            setError(err.response?.data?.detail || 'Failed to fetch slots');
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchSlots();
    }, [selectedDate]);

    return (
        <div className="slot-list">
            <h2>Available Slots</h2>
            <input 
                type="date" 
                value={selectedDate} 
                onChange={(e) => setSelectedDate(e.target.value)}
                min={new Date().toISOString().split('T')[0]}
            />
            
            {loading && <p>Loading...</p>}
            {error && <p className="error">{error}</p>}
            
            <div className="slots-grid">
                {slots.length === 0 && !loading && <p>No available slots for this date</p>}
                {slots.map(slot => (
                    <div key={slot.id} className="slot">
                        <p>{slot.time_slot}</p>
                        <button onClick={() => onSelectSlot(slot)}>Book</button>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default SlotList;
