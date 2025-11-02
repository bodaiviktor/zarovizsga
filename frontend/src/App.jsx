import React, { useState } from 'react';
import Login from './pages/Login';
import Students from './pages/Students';

export default function App(){
  const [user, setUser] = useState(null);
  return (<div style={{padding:20}}>
    {!user ? <Login onLogin={setUser}/> : <Students />}
  </div>);
}
