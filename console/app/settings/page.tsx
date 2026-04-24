import { apiGet } from "@/client/api/http"
import { GenericPanel } from "@/components/records/domain-panels"

export default async function Settings() {
  const config = await apiGet<Record<string, unknown>>("/api/v1/config/public").catch(() => ({}))
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Settings</h1><p style={{ color: "var(--muted)" }}>Public runtime settings and guardrails for local deterministic operation.</p></div><GenericPanel title="Public Config" rows={[config]} /></div>
}
