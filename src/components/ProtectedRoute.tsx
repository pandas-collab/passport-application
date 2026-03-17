import React, { Navigate, useEffect, useState } from 'react';

interface Props {
  children: JSX.Element;
}

const ProtectedRoute: React.FC<Props> = ({ children }) => {
  const [authed, setAuthed] = useState<boolean | null>(null);

  useEffect(() => {
    const token = localStorage.getItem('token');
    setAuthed(!!token);
  }, []);

  if (authed === null) return <p className="text-center mt-10">Loading...</p>;
  return authed ? children : <Navigate to="/login" replace />;
};

export default ProtectedRoute;
