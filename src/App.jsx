import React from 'react';
import { useRoutes } from 'react-router-dom';
import SlotList from './components/SlotList';

const App = () => {
  const routes = useRoutes([
    { path: '/', element: <SlotList /> },
  ]);
  return routes;
};

export default App;
