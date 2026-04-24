import { apiGet } from "@/client/api/http"
import type { Provider } from "@/client/api/types"
import { ProviderPanel } from "@/components/records/domain-panels"

export default async function ModelTargets() {
  const providers = await apiGet<Provider[]>("/api/v1/providers").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Model Target Registry</h1><p style={{ color: "var(--muted)" }}>Provider availability and configuration status without exposing secret values.</p></div><ProviderPanel providers={providers} /></div>
}
