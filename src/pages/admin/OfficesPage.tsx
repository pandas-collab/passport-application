import React, { useEffect, useState } from "react";
import axiosClient from "../../axiosClient";

interface Office {
  id: number;
  office_name: string;
  address: string;
  open_time: string;
  close_time: string;
  slot_duration_minutes: number;
}

interface OfficeForm {
  office_name: string;
  address: string;
  open_time: string;
  close_time: string;
  slot_duration_minutes: number;
}

export default function OfficesPage() {
  const [offices, setOffices] = useState<Office[]>([]);
  const [editingOffice, setEditingOffice] = useState<Office | null>(null);
  const [formData, setFormData] = useState<OfficeForm>({
    office_name: "",
    address: "",
    open_time: "09:00:00",
    close_time: "17:00:00",
    slot_duration_minutes: 30
  });

  const fetchOffices = async () => {
    try {
      const res = await axiosClient.get("/api/offices");
      setOffices(res.data);
    } catch (error) {
      console.error("Failed to fetch offices:", error);
    }
  };

  useEffect(() => {
    fetchOffices();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    try {
      if (editingOffice) {
        await axiosClient.put(`/api/offices/${editingOffice.id}`, formData);
      } else {
        await axiosClient.post("/api/offices", formData);
      }
      
      setFormData({
        office_name: "",
        address: "",
        open_time: "09:00:00",
        close_time: "17:00:00",
        slot_duration_minutes: 30
      });
      setEditingOffice(null);
      fetchOffices();
    } catch (error) {
      console.error("Failed to save office:", error);
    }
  };

  const handleEdit = (office: Office) => {
    setEditingOffice(office);
    setFormData({
      office_name: office.office_name,
      address: office.address,
      open_time: office.open_time,
      close_time: office.close_time,
      slot_duration_minutes: office.slot_duration_minutes
    });
  };

  const handleDelete = async (id: number) => {
    if (window.confirm("Are you sure you want to delete this office?")) {
      try {
        await axiosClient.delete(`/api/offices/${id}`);
        fetchOffices();
      } catch (error) {
        console.error("Failed to delete office:", error);
      }
    }
  };

  const handleGenerateSlots = async (officeId: number, date: string) => {
    try {
      await axiosClient.post(`/api/offices/${officeId}/generate-slots`, { date });
      alert("Slots generated successfully!");
    } catch (error) {
      console.error("Failed to generate slots:", error);
      alert("Failed to generate slots. Please try again.");
    }
  };

  return (
    <div className="container mx-auto p-6">
      <h1 className="text-3xl font-bold mb-6">Office Management</h1>
      
      <div className="mb-8">
        <h2 className="text-xl font-semibold mb-4">{editingOffice ? "Edit Office" : "Add New Office"}</h2>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium">Office Name</label>
            <input
              type="text"
              value={formData.office_name}
              onChange={(e) => setFormData({ ...formData, office_name: e.target.value })}
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm"
              required
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium">Address</label>
            <input
              type="text"
              value={formData.address}
              onChange={(e) => setFormData({ ...formData, address: e.target.value })}
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm"
              required
            />
          </div>
          
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium">Open Time</label>
              <input
                type="time"
                value={formData.open_time}
                onChange={(e) => setFormData({ ...formData, open_time: e.target.value })}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm"
                required
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium">Close Time</label>
              <input
                type="time"
                value={formData.close_time}
                onChange={(e) => setFormData({ ...formData, close_time: e.target.value })}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm"
                required
              />
            </div>
          </div>
          
          <div>
            <label className="block text-sm font-medium">Slot Duration (minutes)</label>
            <input
              type="number"
              min="1"
              value={formData.slot_duration_minutes}
              onChange={(e) => setFormData({ ...formData, slot_duration_minutes: parseInt(e.target.value) })}
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm"
              required
            />
          </div>
          
          <div className="flex gap-2">
            <button type="submit" className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700">
              {editingOffice ? "Update Office" : "Add Office"}
            </button>
            {editingOffice && (
              <button
                type="button"
                onClick={() => {
                  setEditingOffice(null);
                  setFormData({
                    office_name: "",
                    address: "",
                    open_time: "09:00:00",
                    close_time: "17:00:00",
                    slot_duration_minutes: 30
                  });
                }}
                className="bg-gray-300 text-gray-700 px-4 py-2 rounded-md hover:bg-gray-400"
              >
                Cancel Edit
              </button>
            )}
          </div>
        </form>
      </div>
      
      <div>
        <h2 className="text-xl font-semibold mb-4">Existing Offices</h2>
        {offices.length === 0 ? (
          <p className="text-gray-500">No offices found</p>
        ) : (
          <div className="space-y-4">
            {offices.map((office) => (
              <div key={office.id} className="border rounded-lg p-4">
                <div className="flex justify-between items-start">
                  <div>
                    <h3 className="font-semibold text-lg">{office.office_name}</h3>
                    <p className="text-gray-600">{office.address}</p>
                    <p className="text-sm text-gray-500">
                      Hours: {office.open_time} - {office.close_time} | 
                      Slot Duration: {office.slot_duration_minutes} minutes
                    </p>
                  </div>
                  <div className="flex gap-2">
                    <button
                      onClick={() => handleEdit(office)}
                      className="bg-yellow-500 text-white px-3 py-1 rounded text-sm hover:bg-yellow-600"
                    >
                      Edit
                    </button>
                    <button
                      onClick={() => handleDelete(office.id)}
                      className="bg-red-500 text-white px-3 py-1 rounded text-sm hover:bg-red-600"
                    >
                      Delete
                    </button>
                  </div>
                </div>
                
                <div className="mt-3 pt-3 border-t">
                  <div className="flex items-center gap-2">
                    <label className="text-sm font-medium">Generate Slots:</label>
                    <input
                      type="date"
                      className="border rounded px-2 py-1 text-sm"
                      onChange={(e) => {
                        if (e.target.value) {
                          handleGenerateSlots(office.id, e.target.value);
                        }
                      }}
                    />
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
