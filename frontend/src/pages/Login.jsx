import React, { useState } from 'react';
import API, { setToken } from '../services/api';
export default function Login({ onLogin }){
  const [u,setU]=useState('admin'); const [p,setP]=useState('jelszo123');
  const submit = async ()=>{
    const r = await API.post('/auth/login',{ username:u, password:p });
    setToken(r.data.token); onLogin(r.data);
  };
  return (<div>
    <h2>Bejelentkezés</h2>
    <input placeholder="username" value={u} onChange={e=>setU(e.target.value)}/>
    <input placeholder="password" value={p} onChange={e=>setP(e.target.value)} type="password"/>
    <button onClick={submit}>Bejelentkezés</button>
  </div>);
}
