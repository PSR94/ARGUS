import { apiGet } from "@/client/api/http"
import type { Finding } from "@/client/api/types"
import { FindingsPanel } from "@/components/records/domain-panels"

export default async function FindingsExplorer() {
  const findings = await apiGet<Finding[]>("/api/v1/findings").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Findings Explorer</h1><p style={{ color: "var(--muted)" }}>Evidence, policy links, affected cases, and remediation for failed evaluations.</p></div><FindingsPanel findings={findings} /></div>
}
