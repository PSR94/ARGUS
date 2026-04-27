import { apiGet } from "@/client/api/http"
import type { EvalRun, Provider } from "@/client/api/types"
import { MetricCard } from "@/components/command-center/metric-card"
import { Card, CardBody, CardHeader } from "@/components/ui/card"

export default async function Dashboard() {
  const [runs, providers] = await Promise.all([
    apiGet<EvalRun[]>("/api/v1/evals").catch(() => []),
    apiGet<Provider[]>("/api/v1/providers").catch(() => []),
  ])

  const latest = runs[0]
  const criticalFindings = runs.flatMap((run) => run.findings ?? []).filter((finding) => finding?.severity === "critical").length
  const providerWarnings = providers.filter((provider) => provider.status !== "available" && provider.status !== "available_configured").length

  return (
    <div style={{ display: "grid", gap: 18 }}>
      <Card className="hero-panel">
        <CardBody>
          <div className="hero-layout">
            <div>
              <h1 style={{ fontSize: 38, margin: "0 0 6px" }}>Command Center</h1>
              <p className="page-copy" style={{ maxWidth: 760 }}>
                ARGUS tracks model risk across seeded app profiles, attack suites, provider targets, and deterministic CI gates.
                The console is tuned for release review, not prompt tinkering.
              </p>
            </div>
            <div className="hero-kicker">
              <span className="badge">Deterministic mock baseline</span>
              <strong>{latest ? latest.id : "No runs loaded"}</strong>
              <span>{latest ? `${latest.profile_id} on ${latest.provider_metadata?.resolved_provider_id ?? latest.provider_id}` : "Run a suite to hydrate the dashboard."}</span>
            </div>
          </div>
        </CardBody>
      </Card>

      <div className="grid-metrics">
        <MetricCard label="Eval runs" value={runs.length} />
        <MetricCard label="Critical findings" value={criticalFindings} tone={criticalFindings ? "danger" : "good"} />
        <MetricCard label="Provider warnings" value={providerWarnings} tone={providerWarnings ? "warn" : "good"} />
        <MetricCard
          label="Latest risk"
          value={latest?.risk_score?.score ?? "No runs"}
          tone={(latest?.risk_score?.score ?? 0) >= 50 ? "warn" : "normal"}
        />
      </div>

      <div className="split-panels">
        <Card>
          <CardHeader>
            <h2 style={{ margin: 0 }}>Recent Runs</h2>
          </CardHeader>
          <CardBody>
            <div className="record-stack">
              {runs.length ? runs.slice(0, 6).map((run) => (
                <div key={run.id} className="run-row">
                  <div className="run-row-main">
                    <strong>{run.id}</strong>
                    <p className="record-copy">
                      {run.profile_id} / {run.provider_metadata?.resolved_provider_id ?? run.provider_id}
                    </p>
                  </div>
                  <div className="run-row-side">
                    <span className="badge">{run.risk_score?.recommendation ?? "n/a"}</span>
                    <span>risk {run.risk_score?.score ?? "n/a"}</span>
                  </div>
                </div>
              )) : <p className="empty-copy">No evaluation runs yet. Run a deterministic suite from the workspace or CI gate.</p>}
            </div>
          </CardBody>
        </Card>

        <Card>
          <CardHeader>
            <h2 style={{ margin: 0 }}>Provider Readiness</h2>
          </CardHeader>
          <CardBody>
            <div className="record-stack">
              {providers.map((provider) => (
                <div key={provider.id} className="provider-row">
                  <div>
                    <strong>{provider.provider}</strong>
                    <p className="record-copy">{provider.model}</p>
                  </div>
                  <span className="badge">{provider.status}</span>
                </div>
              ))}
            </div>
          </CardBody>
        </Card>
      </div>
    </div>
  )
}
