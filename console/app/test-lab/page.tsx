import { apiGet } from "@/client/api/http"
import type { TestSuite } from "@/client/api/types"
import { SuitePanel } from "@/components/records/domain-panels"

export default async function TestLab() {
  const suites = await apiGet<TestSuite[]>("/api/v1/test-suites").catch(() => [])
  return <div style={{ display: "grid", gap: 18 }}><div><h1 style={{ fontSize: 34, margin: 0 }}>Red-Team Test Lab</h1><p style={{ color: "var(--muted)" }}>Versioned adversarial suites mapped to policies, categories, and expected behavior.</p></div><SuitePanel suites={suites} /></div>
}
