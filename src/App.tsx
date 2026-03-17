import React from 'react';
import { Route, Routes } from "react-router-dom";
import LoginPage from "./pages/LoginPage";
import './styles/index.css';

function App() {
  return (
    <div className="App">
      <Routes>
        <Route path="/login" element={<LoginPage />} />
      </Routes>
      <header className="App-header">
        <h1>Passport Booking System</h1>
      </header>
    </div>
  );
}

export default App;
