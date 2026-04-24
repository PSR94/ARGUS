const API_BASE = process.env.NEXT_PUBLIC_ARGUS_API_BASE || 'http://localhost:8080'
export async function apiGet<T>(path: string): Promise<T> { const res = await fetch(`${API_BASE}${path}`, { cache: 'no-store' }); if (!res.ok) throw new Error(`ARGUS API ${res.status}`); return res.json() }
export async function apiPost<T>(path: string, body: unknown): Promise<T> { const res = await fetch(`${API_BASE}${path}`, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(body), cache:'no-store' }); if (!res.ok) throw new Error(`ARGUS API ${res.status}`); return res.json() }
