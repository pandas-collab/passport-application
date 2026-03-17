<script setup lang="ts">
import { reactive, onMounted } from 'vue';
import axios from 'axios';

type Office = {
  id: number;
  office_name: string;
  office_address: string;
  phone: string;
};

type Form = {
  office_name: string;
  office_address: string;
  phone: string;
};

const state = reactive<{
  offices: Office[];
  form: Form;
  editing?: Office;
}>({
  offices: [],
  form: {
    office_name: '',
    office_address: '',
    phone: '',
  },
});

const token = localStorage.getItem('token');
const api = axios.create({
  baseURL: import.meta.env.MODE === 'development' 
    ? 'http://localhost:8000' 
    : 'https://api.passport.local',
  headers: {
    Authorization: `Bearer ${token}`,
  },
});

const load = async () => {
  const response = await api.get('/api/offices');
  state.offices = response.data;
};

const save = async () => {
  try {
    if (state.editing) {
      await api.put(`/api/offices/${state.editing.id}`, state.form);
    } else {
      await api.post('/api/offices', state.form);
    }
    reset();
    await load();
  } catch (error) {
    console.error('Error saving office:', error);
  }
};

const reset = () => {
  state.editing = undefined;
  state.form = {
    office_name: '',
    office_address: '',
    phone: '',
  };
};

const edit = (office: Office) => {
  state.editing = office;
  state.form = {
    office_name: office.office_name,
    office_address: office.office_address,
    phone: office.phone,
  };
};

const remove = async (id: number) => {
  try {
    await api.delete(`/api/offices/${id}`);
    await load();
  } catch (error) {
    console.error('Error deleting office:', error);
  }
};

const generateSlots = async (office: Office) => {
  const date = prompt('Date (YYYY-MM-DD)', new Date().toISOString().split('T')[0]);
  const startTime = prompt('Start time (HH:MM)', '09:00');
  const endTime = prompt('End time (HH:MM)', '17:00');
  const duration = prompt('Slot duration (minutes)', '30');
  
  if (date && startTime && endTime && duration) {
    try {
      await api.post(`/api/offices/${office.id}/generate-slots`, {
        date,
        start_time: startTime,
        end_time: endTime,
        slot_duration_mins: parseInt(duration),
      });
      alert(`Slots generated for ${office.office_name} on ${date}`);
    } catch (error) {
      console.error('Error generating slots:', error);
      alert('Failed to generate slots');
    }
  }
};

onMounted(() => {
  load();
});
</script>

<template>
  <div style="padding: 20px;">
    <h2>Office Management</h2>
    
    <form @submit.prevent="save" style="margin-bottom: 30px;">
      <div style="margin-bottom: 10px;">
        <input 
          v-model="state.form.office_name" 
          placeholder="Office Name" 
          required
          style="padding: 8px; margin-right: 10px;"
        />
        <input 
          v-model="state.form.office_address" 
          placeholder="Address"
          required
          style="padding: 8px; margin-right: 10px;"
        />
        <input 
          v-model="state.form.phone"
          placeholder="Phone"
          required
          style="padding: 8px; margin-right: 10px;"
        />
        <button type="submit" style="padding: 8px 16px;">
          {{ state.editing ? 'Update' : 'Create' }}
        </button>
        <button 
          type="button" 
          @click="reset" 
          v-if="state.editing"
          style="padding: 8px 16px; margin-left: 10px;"
        >
          Cancel
        </button>
      </div>
    </form>

    <table border="1" cellpadding="8" style="border-collapse: collapse;">
      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Address</th>
          <th>Phone</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="office in state.offices" :key="office.id">
          <td>{{ office.id }}</td>
          <td>{{ office.office_name }}</td>
          <td>{{ office.office_address }}</td>
          <td>{{ office.phone }}</td>
          <td>
            <button @click="edit(office)" style="margin-right: 5px;">Edit</button>
            <button @click="remove(office.id)" style="margin-right: 5px;">Delete</button>
            <button @click="generateSlots(office)">Generate Slots</button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
