import './globals.css'
import type { Metadata } from 'next'
import { Sidebar } from '@/components/navigation/sidebar'
export const metadata: Metadata = { title: 'ARGUS', description: 'LLM red team, guardrail, and model risk evaluation platform' }
export default function RootLayout({ children }: { children: React.ReactNode }) { return <html lang="en"><body><div className="argus-shell"><Sidebar/><main className="argus-main">{children}</main></div></body></html> }
