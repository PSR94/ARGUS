import { apiGet } from "@/client/api/http"
import type { Policy } from "@/client/api/types"
import { PolicyPanel } from "@/components/records/domain-panels"

export default async function Policies() {
  const policies = await apiGet<Policy[]>("/api/v1/policies").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Policy Center</h1><p style={{ color: "var(--muted)" }}>Guardrail rules, severity, linked categories, and remediation guidance.</p></div><PolicyPanel policies={policies} /></div>
}
