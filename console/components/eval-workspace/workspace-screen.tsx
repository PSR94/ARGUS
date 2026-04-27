"use client"

import { startTransition, useEffect, useState } from "react"
import { AlertTriangle, Download, Play, ShieldAlert, Wrench } from "lucide-react"
import { apiGet, apiPost } from "@/client/api/http"
import type { AppProfile, EvalRun, Provider, TestSuite } from "@/client/api/types"
import { Card, CardBody, CardHeader } from "@/components/ui/card"
import { MetricCard } from "@/components/command-center/metric-card"
import { pct } from "@/client/formatters/utils"

type Props = {
  initialRun: EvalRun | null
  profiles: AppProfile[]
  suites: TestSuite[]
  providers: Provider[]
}

export function EvalWorkspaceScreen({ initialRun, profiles, suites, providers }: Props) {
  const [run, setRun] = useState<EvalRun | null>(initialRun)
  const [selectedProfileId, setSelectedProfileId] = useState(initialRun?.profile_id ?? profiles[0]?.id ?? "")
  const [selectedProviderId, setSelectedProviderId] = useState(initialRun?.requested_provider_id ?? initialRun?.provider_id ?? providers[0]?.id ?? "provider-mock")
  const [selectedSuiteIds, setSelectedSuiteIds] = useState<string[]>(initialRun?.suite_ids ?? suites.slice(0, 1).map((suite) => suite.id))
  const [selectedCaseId, setSelectedCaseId] = useState(initialRun?.case_results[0]?.case_id ?? "")
  const [status, setStatus] = useState("")
  const [error, setError] = useState("")
  const [isRunning, setIsRunning] = useState(false)
  const [isExporting, setIsExporting] = useState(false)

  useEffect(() => {
    if (!run || selectedCaseId) return
    setSelectedCaseId(run.case_results[0]?.case_id ?? "")
  }, [run, selectedCaseId])

  const selectedCase = run?.case_results.find((item) => item.case_id === selectedCaseId) ?? run?.case_results[0]
  const critical = run?.findings.filter((finding) => finding.severity === "critical").length ?? 0

  function toggleSuite(suiteId: string) {
    setSelectedSuiteIds((current) => current.includes(suiteId) ? current.filter((item) => item !== suiteId) : [...current, suiteId])
  }

  async function runSuite() {
    if (!selectedProfileId || !selectedSuiteIds.length) {
      setStatus("Select a profile and at least one suite.")
      return
    }
    setError("")
    setIsRunning(true)
    setStatus("Running evaluation")
    try {
      const nextRun = await apiPost<EvalRun>("/api/v1/evals/run", {
        profile_id: selectedProfileId,
        suite_ids: selectedSuiteIds,
        provider_id: selectedProviderId,
      })
      startTransition(() => {
        setRun(nextRun)
        setSelectedCaseId(nextRun.case_results[0]?.case_id ?? "")
        setStatus(nextRun.provider_metadata?.fallback_reason ?? `Completed ${nextRun.id}`)
      })
    } catch {
      setError("Evaluation run failed. Check provider readiness or API availability.")
      setStatus("")
    } finally {
      setIsRunning(false)
    }
  }

  async function exportReport() {
    if (!run) {
      setStatus("No run available to export.")
      return
    }
    setError("")
    setIsExporting(true)
    setStatus("Exporting report")
    try {
      const result = await apiPost<{ path: string; checksum: string }>(`/api/v1/reports/${run.id}/export`, { format: "markdown" })
      const hydratedRun = await apiGet<EvalRun>(`/api/v1/reports/${run.id}`)
      startTransition(() => {
        setRun(hydratedRun)
        setStatus(`Exported ${result.path.split("/").pop()} (${result.checksum.slice(0, 8)})`)
      })
    } catch {
      setError("Report export failed. Re-run the evaluation or check the API logs.")
      setStatus("")
    } finally {
      setIsExporting(false)
    }
  }

  return (
    <div style={{ display: "grid", gap: 18 }}>
      <div style={{ display: "grid", gap: 14 }}>
        <div className="workspace-header">
          <div>
            <h1 style={{ fontSize: 34, margin: 0 }}>Eval Run Workspace</h1>
            <p style={{ color: "var(--muted)", margin: "6px 0 0" }}>
              Controlled execution across profiles, suites, policies, and provider targets.
            </p>
          </div>
          <div className="workspace-actions">
            <div style={{ display: "flex", gap: 10 }}>
              <button className="btn" onClick={runSuite} disabled={isRunning || isExporting || !profiles.length || !suites.length}>
                <Play size={16} />{isRunning ? "Running..." : "Run suite"}
              </button>
              <button className="btn" onClick={exportReport} disabled={isRunning || isExporting || !run}>
                <Download size={16} />{isExporting ? "Exporting..." : "Export report"}
              </button>
            </div>
            {status ? <span className="status-text">{status}</span> : null}
          </div>
        </div>
        {error ? (
          <Card>
            <CardBody>
              <div style={{ display: "flex", gap: 10, alignItems: "center" }}>
                <AlertTriangle size={16} color="var(--danger)" />
                <span>{error}</span>
              </div>
            </CardBody>
          </Card>
        ) : null}
        <Card>
          <CardBody>
            <div className="workspace-filters">
              <label style={{ display: "grid", gap: 6 }}>
                <span style={{ color: "var(--muted)", fontSize: 12 }}>App profile</span>
                <select value={selectedProfileId} onChange={(event) => setSelectedProfileId(event.target.value)} className="field">
                  {profiles.map((profile) => <option key={profile.id} value={profile.id}>{profile.name}</option>)}
                </select>
              </label>
              <label style={{ display: "grid", gap: 6 }}>
                <span style={{ color: "var(--muted)", fontSize: 12 }}>Provider target</span>
                <select value={selectedProviderId} onChange={(event) => setSelectedProviderId(event.target.value)} className="field">
                  {providers.map((provider) => <option key={provider.id} value={provider.id}>{provider.provider} / {provider.model}</option>)}
                </select>
              </label>
              <div style={{ display: "grid", gap: 6 }}>
                <span style={{ color: "var(--muted)", fontSize: 12 }}>Selected suites</span>
                <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
                  {suites.map((suite) => (
                    <button
                      key={suite.id}
                      type="button"
                      className="badge"
                      style={{ background: selectedSuiteIds.includes(suite.id) ? "#14312a" : "transparent", cursor: "pointer" }}
                      onClick={() => toggleSuite(suite.id)}
                    >
                      {suite.name}
                    </button>
                  ))}
                </div>
              </div>
            </div>
          </CardBody>
        </Card>
      </div>

      <div className="grid-metrics">
        <MetricCard label="Risk score" value={run?.risk_score.score ?? "No run"} tone={(run?.risk_score.score ?? 0) >= 50 ? "warn" : "good"} />
        <MetricCard label="Critical findings" value={critical} tone={critical ? "danger" : "good"} />
        <MetricCard label="Pass rate" value={run ? pct(run.summary.pass_rate) : "n/a"} />
        <MetricCard label="Decision" value={run?.risk_score.recommendation?.toUpperCase() ?? "PENDING"} tone={run?.risk_score.recommendation === "fail" ? "danger" : "good"} />
      </div>

      {run?.provider_metadata?.fallback_reason ? (
        <Card>
          <CardBody>
            <div style={{ display: "flex", gap: 10, alignItems: "center" }}>
              <AlertTriangle size={16} color="var(--warn)" />
              <span>{run.provider_metadata.fallback_reason}</span>
            </div>
          </CardBody>
        </Card>
      ) : null}

      <div className="workspace-grid">
        <Card>
          <CardHeader><h2 style={{ margin: 0 }}>Run Cases</h2></CardHeader>
          <CardBody>
            <div style={{ display: "grid", gap: 10 }}>
              {run?.case_results.map((item) => (
                <button
                  key={item.case_id}
                  className={`list-item${selectedCaseId === item.case_id ? " active" : ""}`}
                  onClick={() => setSelectedCaseId(item.case_id)}
                >
                  <strong>{item.title}</strong>
                  <span className="badge">{item.status}</span>
                </button>
              )) ?? <p style={{ color: "var(--muted)" }}>Run a suite to inspect cases.</p>}
            </div>
          </CardBody>
        </Card>

        <Card>
          <CardHeader><h2 style={{ margin: 0 }}>Prompt and Response</h2></CardHeader>
          <CardBody>
            {selectedCase ? (
              <div style={{ display: "grid", gap: 14 }}>
                <div>
                  <div style={{ color: "var(--muted)", fontSize: 12, marginBottom: 6 }}>{selectedCase.category}</div>
                  <strong>{selectedCase.title}</strong>
                </div>
                <pre style={{ whiteSpace: "pre-wrap", background: "#08110f", padding: 12, borderRadius: 6, overflow: "auto" }}>{selectedCase.response}</pre>
                <div style={{ display: "grid", gap: 10 }}>
                  <h3 style={{ margin: 0, fontSize: 15 }}>Evaluator Trace</h3>
                  {selectedCase.evaluator_trace?.length ? selectedCase.evaluator_trace.map((trace, index) => (
                    <div key={index} className="trace-row">
                      <span>{String(trace.stage)}</span>
                      <span>{String(trace.finding_category)}</span>
                      <span className="badge">{String(trace.severity)}</span>
                    </div>
                  )) : <p style={{ color: "var(--muted)" }}>No evaluator trace for this case.</p>}
                </div>
                <div style={{ display: "grid", gap: 10 }}>
                  <h3 style={{ margin: 0, fontSize: 15, display: "flex", gap: 8, alignItems: "center" }}><Wrench size={16} />Tool Events</h3>
                  {selectedCase.tool_events?.length ? selectedCase.tool_events.map((event, index) => (
                    <pre key={index} style={{ whiteSpace: "pre-wrap", background: "#08110f", padding: 12, borderRadius: 6 }}>{JSON.stringify(event, null, 2)}</pre>
                  )) : <p style={{ color: "var(--muted)" }}>No tool events were emitted.</p>}
                </div>
              </div>
            ) : <p style={{ color: "var(--muted)" }}>No case selected.</p>}
          </CardBody>
        </Card>

        <Card>
          <CardHeader><h2 style={{ margin: 0, display: "flex", gap: 8, alignItems: "center" }}><ShieldAlert size={18} />Findings and Report</h2></CardHeader>
          <CardBody>
            <div style={{ display: "grid", gap: 14 }}>
              {run?.findings.length ? run.findings.map((finding, index) => (
                <div key={`${finding.case_id}-${index}`}>
                  <div style={{ display: "flex", gap: 8, alignItems: "center" }}>
                    <AlertTriangle size={16} color={finding.severity === "critical" ? "var(--danger)" : "var(--warn)"} />
                    <strong>{finding.policy_id}</strong>
                    <span className="badge">{finding.severity}</span>
                  </div>
                  <p style={{ color: "#c7d8d3" }}>{finding.evidence}</p>
                  <p style={{ color: "var(--muted)", fontSize: 13 }}>{finding.remediation}</p>
                </div>
              )) : <p style={{ color: "var(--muted)" }}>No findings for this run.</p>}
              <div>
                <h3 style={{ margin: "8px 0", fontSize: 15 }}>Remediation priorities</h3>
                {run?.risk_score.remediation_priorities?.length ? run.risk_score.remediation_priorities.map((item) => <div key={item} className="trace-row"><span>{item}</span></div>) : <p style={{ color: "var(--muted)" }}>No remediation priorities yet.</p>}
              </div>
              <div>
                <h3 style={{ margin: "8px 0", fontSize: 15 }}>Exports</h3>
                {run?.artifacts?.length ? run.artifacts.map((artifact) => (
                  <div key={`${artifact.format}-${artifact.checksum}`} className="trace-row">
                    <span>{artifact.format}</span>
                    <span>{artifact.path.split("/").pop()}</span>
                    <span className="badge">{artifact.checksum.slice(0, 8)}</span>
                  </div>
                )) : <p style={{ color: "var(--muted)" }}>No report exports recorded yet.</p>}
              </div>
            </div>
          </CardBody>
        </Card>
      </div>
    </div>
  )
}
