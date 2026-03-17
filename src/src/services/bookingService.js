const BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export async function createBooking(token, slotId) {
  const res = await fetch(`${BASE}/api/bookings`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({slot_id: slotId}),
  });

  if (!res.ok) return {error: true, status: res.status};
  const data = await res.json(); // snake_case
  return {data};                 // pass-through
}
