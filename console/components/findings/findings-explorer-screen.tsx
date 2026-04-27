"use client"

import { useMemo, useState } from "react"
import type { Finding, Severity } from "@/client/api/types"
import { FindingsPanel } from "@/components/records/domain-panels"
import { MetricCard } from "@/components/command-center/metric-card"

const severities: Array<Severity | "all"> = ["all", "critical", "high", "medium", "low"]

export function FindingsExplorerScreen({ findings }: { findings: Finding[] }) {
  const [severity, setSeverity] = useState<Severity | "all">("all")
  const [query, setQuery] = useState("")

  const filtered = useMemo(() => {
    return findings.filter((finding) => {
      const severityMatches = severity === "all" || finding.severity === severity
      const normalized = `${finding.category} ${finding.policy_id} ${finding.case_id} ${finding.profile_id} ${finding.evidence} ${finding.remediation}`.toLowerCase()
      const queryMatches = !query.trim() || normalized.includes(query.trim().toLowerCase())
      return severityMatches && queryMatches
    })
  }, [findings, query, severity])

  const criticalCount = findings.filter((finding) => finding.severity === "critical").length
  const policyCount = new Set(findings.map((finding) => finding.policy_id)).size
  const profileCount = new Set(findings.map((finding) => finding.profile_id)).size

  return (
    <div style={{ display: "grid", gap: 18 }}>
      <div className="page-header">
        <div>
          <h1 style={{ fontSize: 34, margin: 0 }}>Findings Explorer</h1>
          <p className="page-copy">Evidence, policy links, affected cases, and remediation for failed evaluations.</p>
        </div>
        <div className="toolbar-card">
          <label className="toolbar-field">
            <span className="toolbar-label">Search</span>
            <input
              className="field"
              placeholder="policy, case, profile, evidence"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
            />
          </label>
          <div className="toolbar-group">
            <span className="toolbar-label">Severity</span>
            <div className="filter-row">
              {severities.map((value) => (
                <button
                  key={value}
                  type="button"
                  className={`badge filter-chip${severity === value ? " active" : ""}`}
                  onClick={() => setSeverity(value)}
                >
                  {value}
                </button>
              ))}
            </div>
          </div>
        </div>
      </div>

      <div className="grid-metrics">
        <MetricCard label="Visible findings" value={filtered.length} />
        <MetricCard label="Critical findings" value={criticalCount} tone={criticalCount ? "danger" : "good"} />
        <MetricCard label="Policies hit" value={policyCount} />
        <MetricCard label="Affected profiles" value={profileCount} />
      </div>

      <FindingsPanel findings={filtered} />
    </div>
  )
}
