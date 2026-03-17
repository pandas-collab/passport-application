import React, { useEffect, useState } from 'react';
import { Calendar, momentLocalizer, Views } from 'react-big-calendar';
import moment from 'moment';
import DatePicker from 'react-datepicker';
import 'react-datepicker/dist/react-datepicker.css';
import 'react-big-calendar/lib/css/react-big-calendar.css';

const localizer = momentLocalizer(moment);

export interface Slot {
  id: number;
  office_id: number;
  date: string;
  start_time: string;
  end_time: string;
  booked: boolean;
}

const SlotList: React.FC = () => {
  const [date, setDate] = useState<Date>(new Date());
  const [slots, setSlots] = useState<Slot[]>([]);

  const fetchSlots = async (selectedDate: Date) => {
    const dateStr = selectedDate.toISOString().split('T')[0];
    const res = await fetch(
      `http://localhost:8000/api/slots?date=${dateStr}`
    );
    const data: Slot[] = await res.json();
    setSlots(data);
  };

  useEffect(() => {
    fetchSlots(date);
  }, [date]);

  const events = slots.map((slot) => ({
    id: slot.id,
    title: slot.booked ? 'Booked' : 'Available',
    start: new Date(`${slot.date}T${slot.start_time}`),
    end: new Date(`${slot.date}T${slot.end_time}`),
    resource: slot,
  }));

  return (
    <>
      <div style={{ marginBottom: '1rem' }}>
        <label htmlFor="date-picker">Select Date: </label>
        <DatePicker
          id="date-picker"
          selected={date}
          onChange={(newDate) => {
            if (newDate) setDate(newDate);
          }}
          dateFormat="yyyy-MM-dd"
        />
      </div>

      <div style={{ height: 600 }}>
        <Calendar
          localizer={localizer}
          events={events}
          defaultView={Views.DAY}
          views={[Views.DAY]}
          date={date}
          onNavigate={(newDate) => setDate(newDate)}
          eventPropGetter={(event) => ({
            style: {
              backgroundColor: event.resource.booked ? 'red' : 'green',
            },
          })}
        />
      </div>
    </>
  );
};

export default SlotList;
