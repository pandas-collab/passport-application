import React from 'react';
import Header from '../components/Header';
import Footer from '../components/Footer';

const Home = () => {
  return (
    <div className="page-container">
      <Header />
      <main className="main-content">
        <h1>Welcome to MyApp</h1>
        <p>This is the home page content.</p>
      </main>
      <Footer />
    </div>
  );
};

export default Home;
