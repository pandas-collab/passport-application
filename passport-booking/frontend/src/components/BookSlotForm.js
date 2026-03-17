import React from 'react';
import { Formik, Form, Field, ErrorMessage } from 'formik';
import * as Yup from 'yup';
import axios from '@/lib/axios';
import { toast } from '@/lib/toast';

const validationSchema = Yup.object({
  slot_id: Yup.number().required(),
});

export function BookSlotForm({ slotId }) {
  const handleSubmit = async (values, { setSubmitting }) => {
    try {
      await axios.post('/api/bookings', values, {
        headers: {
          Authorization: `Bearer ${localStorage.getItem('access_token')}`,
        },
      });
      toast.success('Slot booked successfully!');
      window.dispatchEvent(new CustomEvent('bookingCompleted'));
    } catch (err) {
      const msg = err?.response?.data?.detail || 'Unable to book slot';
      toast.error(msg);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <Formik
      initialValues={{ slot_id: slotId }}
      validationSchema={validationSchema}
      onSubmit={handleSubmit}
    >
      {({ isSubmitting }) => (
        <Form>
          <Field type="hidden" name="slot_id" />
          <button type="submit" disabled={isSubmitting}>
            Book Slot
          </button>
          <ErrorMessage name="slot_id" component="div" className="error" />
        </Form>
      )}
    </Formik>
  );
}
