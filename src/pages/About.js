import React from 'react';
import Header from '../components/Header';
import Footer from '../components/Footer';

const About = () => {
  return (
    <div className="page-container">
      <Header />
      <main className="main-content">
        <h1>About Us</h1>
        <p>This is the about page content.</p>
      </main>
      <Footer />
    </div>
  );
};

export default About;
