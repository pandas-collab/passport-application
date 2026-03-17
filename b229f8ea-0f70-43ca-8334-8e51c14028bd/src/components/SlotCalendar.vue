<template>
  <div class="slot-calendar">
    <h2>Available Slots</h2>
    <div class="date-picker">
      <label for="date">Select Date:</label>
      <input 
        id="date"
        type="date" 
        v-model="selectedDate" 
        @change="loadSlots"
      />
    </div>
    
    <div v-if="slots.length > 0" class="slots-list">
      <div 
        v-for="slot in slots" 
        :key="slot.id" 
        class="slot-item"
        :class="{ booked: slot.booked }"
      >
        <span class="time">{{ slot.start_time }} - {{ slot.end_time }}</span>
        <button 
          v-if="!slot.booked" 
          @click="bookSlot(slot.id)"
          class="book-btn"
        >
          Book this slot
        </button>
        <span v-else class="booked-label">BOOKED</span>
      </div>
    </div>
    <div v-else-if="slots.length === 0 && selectedDate" class="no-slots">
      No slots available for {{ selectedDate }}
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { fetchSlots, reserveSlot } from '@/services/slot_client'

export default {
  name: 'SlotCalendar',
  setup() {
    const selectedDate = ref(new Date().toISOString().split('T')[0])
    const slots = ref([])

    const loadSlots = async () => {
      try {
        slots.value = await fetchSlots(selectedDate.value)
      } catch (error) {
        console.error('Failed to load slots:', error)
        slots.value = []
      }
    }

    const bookSlot = async (slotId) => {
      try {
        const result = await reserveSlot(slotId)
        alert(`Slot booked successfully! Booking reference: ${result.booking_id}`)
        await loadSlots()
      } catch (error) {
        alert('Failed to book slot: ' + error.message)
      }
    }

    onMounted(() => {
      loadSlots()
    })

    return {
      selectedDate,
      slots,
      loadSlots,
      bookSlot
    }
  }
}
</script>

<style scoped>
.slot-calendar {
  max-width: 600px;
  margin: 0 auto;
  padding: 20px;
}

.date-picker {
  margin-bottom: 20px;
}

.date-picker label {
  display: inline-block;
  margin-right: 10px;
  font-weight: bold;
}

.slots-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.slot-item {
  padding: 15px;
  border: 1px solid #ddd;
  border-radius: 8px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.slot-item.booked {
  background-color: #f5f5f5;
  opacity: 0.7;
}

.time {
  font-family: monospace;
  font-size: 1.1em;
}

.book-btn {
  background-color: #007bff;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
}

.book-btn:hover:not(:disabled) {
  background-color: #0056b3;
}

.booked-label {
  color: #dc3545;
  font-weight: bold;
}

.no-slots {
  text-align: center;
  color: #666;
  margin-top: 20px;
}
</style>
