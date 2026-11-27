export const API=process.env.NEXT_PUBLIC_API_URL||'http://localhost:4000/api';
export function token(){if(typeof window==='undefined')return '';return localStorage.getItem('ts_token')||''}
export async function api(path:string,options:any={}){const res=await fetch(`${API}${path}`,{...options,headers:{'Content-Type':'application/json',...(token()?{Authorization:`Bearer ${token()}`}:{ }),...(options.headers||{})},cache:'no-store'});let data;try{data=await res.json()}catch{data={}}if(!res.ok)throw new Error(data.error||`Request failed (${res.status})`);return data}
