import React, { useEffect, useState } from 'react';
import API from '../services/api';
import ExamModal from './ExamModal';
export default function Students(){
  const [q,setQ]=useState(''); const [students,setStudents]=useState([]);
  const [selected, setSelected] = useState(null);
  useEffect(()=>{ API.get('/students',{ params:{ q }}).then(r=>setStudents(r.data)); },[q]);
  return (<div>
    <h2>Hallgatók</h2>
    <input placeholder="Keresés" value={q} onChange={e=>setQ(e.target.value)}/>
    <ul>{students.map(s=> <li key={s.id}>{s.neptun} - {s.first_name} {s.last_name} <button onClick={()=>setSelected(s)}>Vizsga rögzítése</button></li>)}</ul>
    {selected && <ExamModal student={selected} onClose={()=>setSelected(null)}/>} 
  </div>);
}
