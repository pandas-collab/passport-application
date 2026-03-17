import React from 'react';
import { Box, Typography } from '@mui/material';

const Footer = () => (
  <Box
    component="footer"
    bgcolor="secondary.main"
    color="secondary.contrastText"
    display="flex"
    alignItems="center"
    justifyContent="center"
    height={48}
    mt={4}
  >
    <Typography variant="body2">© 2024 passport-booking</Typography>
  </Box>
);

export default Footer;
