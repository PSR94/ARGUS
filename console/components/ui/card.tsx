import type { ReactNode } from 'react'
export function Card({children, className=''}:{children:ReactNode; className?:string}){return <section className={`card ${className}`}>{children}</section>}
export function CardHeader({children}:{children:ReactNode}){return <div style={{padding:'18px 18px 0'}}>{children}</div>}
export function CardBody({children}:{children:ReactNode}){return <div style={{padding:18}}>{children}</div>}
