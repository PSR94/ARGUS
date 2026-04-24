import { apiGet } from "@/client/api/http"
import type { EvalRun } from "@/client/api/types"
import { RunPanel } from "@/components/records/domain-panels"

export default async function Reports() {
  const runs = await apiGet<EvalRun[]>("/api/v1/evals").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Report Viewer</h1><p style={{ color: "var(--muted)" }}>Review completed runs and export reproducible JSON or Markdown reports from the eval workspace.</p></div><RunPanel runs={runs} /></div>
}
