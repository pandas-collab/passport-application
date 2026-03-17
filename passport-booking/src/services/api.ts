import axios from 'axios';
import { Slot } from '../types/slot';

const API = axios.create({
    baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'
});

API.interceptors.request.use(config => {
    const token = localStorage.getItem('jwt');
    if (token) {
        config.headers['Authorization'] = `Bearer ${token}`;
    }
    return config;
});

export const fetchSlots = async (date: string): Promise<Slot[]> => {
    const res = await API.get('/api/slots', { params: { date } });
    return res.data;
};

export const bookSlot = async (slot_id: number) => {
    const res = await API.post('/api/bookings', { slot_id });
    return res.data;
};
