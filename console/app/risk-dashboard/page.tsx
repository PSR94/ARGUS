import { apiGet } from "@/client/api/http"
import type { EvalRun } from "@/client/api/types"
import { RunPanel } from "@/components/records/domain-panels"

export default async function RiskDashboard() {
  const runs = await apiGet<EvalRun[]>("/api/v1/evals").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Risk Dashboard</h1><p style={{ color: "var(--muted)" }}>Risk scores, pass rates, severity bands, and release recommendations by run.</p></div><RunPanel runs={runs} /></div>
}
