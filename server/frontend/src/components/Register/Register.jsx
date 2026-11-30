import React, {useState} from 'react';
export default function Register(){
 const [form,setForm]=useState({username:'',first_name:'',last_name:'',email:'',password:''});
 const [message,setMessage]=useState('');
 async function submit(e){e.preventDefault();const csrf=document.cookie.match(/(?:^|; )csrftoken=([^;]*)/);const r=await fetch('/api/register/',{method:'POST',headers:{'Content-Type':'application/json','X-CSRFToken':csrf?decodeURIComponent(csrf[1]):''},body:JSON.stringify(form)});const d=await r.json();setMessage(r.ok?'Registration successful':d.error||'Registration failed');}
 return <form onSubmit={submit}><h1>Sign up</h1>{[['username','Username'],['first_name','First Name'],['last_name','Last Name'],['email','Email'],['password','Password']].map(([key,label])=><label key={key}>{label}<input type={key==='password'?'password':key==='email'?'email':'text'} required value={form[key]} onChange={e=>setForm({...form,[key]:e.target.value})}/></label>)}<button type="submit">Register</button><p role="status">{message}</p></form>;
}
