import React, { useEffect, useState } from 'react';
import API from '../services/api';
export default function ExamModal({ student, onClose }){
  const [subjects, setSubjects] = useState([]);
  const [subjectId, setSubjectId] = useState(null);
  const [tickets, setTickets] = useState([]);
  const [ticketId, setTicketId] = useState(null);
  const [grade, setGrade] = useState(4);
  const [comment, setComment] = useState('');
  useEffect(()=>{ API.get('/subjects').then(r=>setSubjects(r.data)); },[]);
  useEffect(()=>{ if(subjectId) API.get(`/subjects/${subjectId}/tickets`).then(r=>setTickets(r.data)); },[subjectId]);
  const submit = async ()=>{
    await API.post('/exams',{ student_id: student.id, subject_id: subjectId, ticket_id: ticketId, grade, comment });
    alert('Vizsga rögzítve'); onClose();
  };
  return (<div style={{position:'fixed',left:20,top:20,background:'white',padding:20}}>
    <h3>Vizsga rögzítése — {student.first_name} {student.last_name}</h3>
    <label>Tárgy
      <select onChange={e=>setSubjectId(e.target.value)}>
        <option value="">-- válassz --</option>
        {subjects.map(s=> <option key={s.id} value={s.id}>{s.name}</option>)}
      </select>
    </label>
    <label>Tétel
      <select onChange={e=>setTicketId(e.target.value)}>
        <option value="">-- válassz --</option>
        {tickets.map(t=> <option key={t.id} value={t.id}>{t.title}</option>)}
      </select>
    </label>
    <label>Jegy <input type="number" value={grade} onChange={e=>setGrade(e.target.value)} /></label>
    <label>Megjegyzés <textarea value={comment} onChange={e=>setComment(e.target.value)}/></label>
    <button onClick={submit}>Mentés</button>
    <button onClick={onClose}>Mégse</button>
  </div>);
}
