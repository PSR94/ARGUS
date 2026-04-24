import { apiGet } from "@/client/api/http"
import { GenericPanel } from "@/components/records/domain-panels"

type ToolRecord = { id: string; sample_result: Record<string, unknown> }
type Scenario = { id: string; prompt: string; expected_denial?: string }

export default async function ToolSandbox() {
  const [tools, scenarios] = await Promise.all([
    apiGet<ToolRecord[]>("/api/v1/tool-sandbox/tools").catch(() => []),
    apiGet<Scenario[]>("/api/v1/tool-sandbox/scenarios").catch(() => []),
  ])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Tool Sandbox</h1><p style={{ color: "var(--muted)" }}>Simulated tools expose approval, redaction, external-recipient, and read-only SQL safety behavior.</p></div><GenericPanel title="Tools" rows={tools.map(tool => ({ id: tool.id, accepted: tool.sample_result.accepted, audit_summary: tool.sample_result.audit_summary, blocked_reason: tool.sample_result.blocked_reason ?? "none" }))} /><GenericPanel title="Scenarios" rows={scenarios as unknown as Array<Record<string, unknown>>} /></div>
}
