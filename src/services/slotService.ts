import axios from 'axios';
import { API_URL } from '../config';

export interface GetSlotsParams {
  date: string;
  office_id?: number;
}

export interface Slot {
  id: number;
  office_id: number;
  date: string;
  start_time: string;
  end_time: string;
  booked: boolean;
}

export const slotService = {
  async getSlots(params: GetSlotsParams): Promise<Slot[]> {
    const response = await axios.get(`${API_URL}/api/slots`, { params });
    return response.data;
  },
};
