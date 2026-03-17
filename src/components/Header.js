import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import './Header.css';

const Header = () => {
  const location = useLocation();
  
  // Active route highlighting for security/accessibility
  const isActive = (path) => {
    return location.pathname === path ? 'active' : '';
  };

  return (
    <header className="app-header" role="banner">
      <nav className="header-nav" role="navigation" aria-label="Main navigation">
        <div className="nav-brand">
          <Link to="/" className="brand-link" aria-label="Home">
            <span className="brand-text">MyApp</span>
          </Link>
        </div>
        
        <ul className="nav-links" role="menubar">
          <li role="none">
            <Link 
              to="/" 
              className={`nav-link ${isActive('/')}`}
              role="menuitem"
              aria-current={location.pathname === '/' ? 'page' : undefined}
            >
              Home
            </Link>
          </li>
          <li role="none">
            <Link 
              to="/about" 
              className={`nav-link ${isActive('/about')}`}
              role="menuitem"
              aria-current={location.pathname === '/about' ? 'page' : undefined}
            >
              About
            </Link>
          </li>
          <li role="none">
            <Link 
              to="/contact" 
              className={`nav-link ${isActive('/contact')}`}
              role="menuitem"
              aria-current={location.pathname === '/contact' ? 'page' : undefined}
            >
              Contact
            </Link>
          </li>
        </ul>
        
        <button 
          className="mobile-menu-toggle" 
          aria-label="Toggle navigation menu"
          aria-controls="primary-navigation"
          aria-expanded="false"
        >
          ☰
        </button>
      </nav>
    </header>
  );
};

export default Header;
