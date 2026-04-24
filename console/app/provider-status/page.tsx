import { apiGet } from "@/client/api/http"
import type { Provider } from "@/client/api/types"
import { ProviderPanel } from "@/components/records/domain-panels"

export default async function ProviderStatus() {
  const providers = await apiGet<Provider[]>("/api/v1/providers").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Provider Status</h1><p style={{ color: "var(--muted)" }}>Availability diagnostics for mock, Ollama, and OpenAI-compatible targets.</p></div><ProviderPanel providers={providers} /></div>
}
