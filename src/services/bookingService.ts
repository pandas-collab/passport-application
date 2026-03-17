import axios from 'axios';
import { API_URL } from '../config';

export interface BookSlotPayload {
  slot_id: number;
}

export interface BookingResponse {
  booking_id: number;
  slot_id: number;
  confirmed_at: string;
}

export const bookingService = {
  async bookSlot(payload: BookSlotPayload): Promise<BookingResponse> {
    const token = localStorage.getItem('access_token');
    const response = await axios.post(
      `${API_URL}/api/bookings`,
      payload,
      {
        headers: {
          Authorization: `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
      }
    );
    return response.data;
  },
};
