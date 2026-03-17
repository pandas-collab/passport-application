import React, { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import {
  AppBar,
  Toolbar,
  Typography,
  Button,
  Box,
  IconButton,
  SwipeableDrawer,
  List,
  ListItemButton,
  ListItemText,
  Avatar,
  useTheme,
  useMediaQuery
} from '@mui/material';
import {
  Menu as MenuIcon,
  AccountCircle,
  CalendarToday,
  Person as PersonIcon,
  Home as HomeIcon
} from '@mui/icons-material';

const Header = () => {
  const [user, setUser] = useState(null);
  const [drawerOpen, setDrawerOpen] = useState(false);
  const navigate = useNavigate();
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('sm'));

  // Fetch user on mount
  useEffect(() => {
    const token = localStorage.getItem('access_token');
    if (!token) return;

    fetch('/api/user/me', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    })
      .then(res => res.ok ? res.json() : Promise.reject())
      .then(data => setUser(data))
      .catch(() => localStorage.removeItem('access_token'));
  }, []);

  const logout = async () => {
    try {
      await fetch('/api/auth/logout', { method: 'POST', credentials: 'include' });
    } catch (e) {
      // ignore
    } finally {
      localStorage.removeItem('access_token');
      setUser(null);
      navigate('/');
    }
  };

  const navLinks = [
    { label: 'Home', path: '/', icon: <HomeIcon /> },
    { label: 'Book', path: '/slots', icon: <CalendarToday /> },
    { label: 'Profile', path: '/profile', icon: <PersonIcon /> }
  ];

  const drawer = (
    <SwipeableDrawer
      anchor="right"
      open={drawerOpen}
      onClose={() => setDrawerOpen(false)}
      onOpen={() => setDrawerOpen(true)}
    >
      <Box sx={{ width: 220, p: 2 }}>
        <Typography variant='h6' mb={2}>Menu</Typography>
        {/* Navigation links */}
        {navLinks.map(link => (
          <ListItemButton
            key={link.path}
            component={Link}
            to={link.path}
            onClick={() => setDrawerOpen(false)}
          >
            <ListItemText primary={link.label} />
          </ListItemButton>
        ))}
        
        {/* Auth section */}
        {user ? (
          <>
            <Typography variant='body2' mt={2}>
              Signed in as <strong>{user.username}</strong>
            </Typography>
            <Button
              variant='outlined'
              color='error'
              fullWidth
              sx={{ mt: 1 }}
              onClick={() => {
                logout();
                setDrawerOpen(false);
              }}
            >
              Logout
            </Button>
          </>
        ) : (
          <Button
            variant="contained"
            fullWidth
            sx={{ mt: 2 }}
            component={Link}
            to="/auth"
            onClick={() => setDrawerOpen(false)}
          >
            Login / Register
          </Button>
        )}
      </Box>
    </SwipeableDrawer>
  );

  return (
    <>
      <AppBar position="sticky" sx={{ height: 64 }}>
        <Toolbar sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Box display="flex" alignItems="center">
            <img src="/src/assets/logo.svg" alt="logo" height={40} style={{ marginRight: 8 }} />
            <Typography variant="h6">passport-booking</Typography>
          </Box>

          {!isMobile && (
            <Box display="flex" gap={2} alignItems="center">
              {navLinks.map(link => (
                <Button
                  key={link.path}
                  color="inherit"
                  component={Link}
                  to={link.path}
                >
                  {link.label}
                </Button>
              ))}
              {user ? (
                <>
                  <Avatar sx={{ width: 28, height: 28 }}>
                    {user.username.charAt(0).toUpperCase()}
                  </Avatar>
                  <Typography variant="body2">{user.username}</Typography>
                  <Button color="inherit" onClick={logout}>Logout</Button>
                </>
              ) : (
                <Button color="inherit" component={Link} to="/auth">Login / Register</Button>
              )}
            </Box>
          )}

          {isMobile && (
            <IconButton
              size="large"
              color="inherit"
              onClick={() => setDrawerOpen(true)}
            >
              <MenuIcon />
            </IconButton>
          )}
        </Toolbar>
      </AppBar>
      {isMobile && drawer}
    </>
  );
};

export default Header;
