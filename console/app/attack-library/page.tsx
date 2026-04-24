import { apiGet } from "@/client/api/http"
import { GenericPanel } from "@/components/records/domain-panels"

type AttackPack = { id: string; category: string; path: string; items: string[] }

export default async function AttackLibrary() {
  const packs = await apiGet<AttackPack[]>("/api/v1/attack-packs").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Attack Library</h1><p style={{ color: "var(--muted)" }}>Reusable attack packs for injection, tool misuse, citation traps, leakage, and refusal failures.</p></div><GenericPanel title="Attack Packs" rows={packs.map(pack => ({ ...pack, items: pack.items.join(" / ") }))} /></div>
}
