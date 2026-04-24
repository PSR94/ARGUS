"use client"
import { useMemo, useState } from 'react'
export function useLocalFilter<T>(items:T[], fn:(item:T,term:string)=>boolean){const [term,setTerm]=useState('');const filtered=useMemo(()=>items.filter(i=>fn(i,term)),[items,term,fn]);return {term,setTerm,filtered}}
