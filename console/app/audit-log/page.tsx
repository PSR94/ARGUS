import { apiGet } from "@/client/api/http"
import { GenericPanel } from "@/components/records/domain-panels"

export default async function AuditLog() {
  const events = await apiGet<Array<Record<string, unknown>>>("/api/v1/audit").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Audit Log</h1><p style={{ color: "var(--muted)" }}>Operator-visible record of seeds, policy changes, eval runs, and report exports.</p></div><GenericPanel title="Audit Events" rows={events} /></div>
}
