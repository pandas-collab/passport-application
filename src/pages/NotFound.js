import React from 'react';
import { Link } from 'react-router-dom';
import Header from '../components/Header';
import Footer from '../components/Footer';

const NotFound = () => {
  return (
    <div className="page-container">
      <Header />
      <main className="main-content error-page">
        <h1>404 - Page Not Found</h1>
        <p>The page you're looking for doesn't exist.</p>
        <Link to="/" className="back-link">
          Go back to home
        </Link>
      </main>
      <Footer />
    </div>
  );
};

export default NotFound;
