import { apiGet } from "@/client/api/http"
import type { AppProfile } from "@/client/api/types"
import { ProfilePanel } from "@/components/records/domain-panels"

export default async function AppProfiles() {
  const profiles = await apiGet<AppProfile[]>("/api/v1/app-profiles").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>App Profile Manager</h1><p style={{ color: "var(--muted)" }}>Profiles define prompts, allowed tools, blocked behaviors, owners, and risk tolerance.</p></div><ProfilePanel profiles={profiles} /></div>
}
