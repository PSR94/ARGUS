import { Card, CardBody, CardHeader } from "@/components/ui/card"
import type { AppProfile, EvalRun, Finding, Policy, Provider, TestSuite } from "@/client/api/types"
import { pct } from "@/client/formatters/utils"

function Empty({ label }: { label: string }) {
  return <p style={{ color: "var(--muted)" }}>No {label} records are available from the control plane.</p>
}

export function ProfilePanel({ profiles }: { profiles: AppProfile[] }) {
  return <Card><CardHeader><h2 style={{ margin: 0 }}>Profiles</h2></CardHeader><CardBody><div style={{ display: "grid", gap: 12 }}>{profiles.length ? profiles.map(profile => <div className="card" style={{ padding: 14 }} key={profile.id}><div style={{ display: "flex", justifyContent: "space-between", gap: 12 }}><strong>{profile.name}</strong><span className="badge">{profile.risk_tolerance}</span></div><p style={{ color: "var(--muted)" }}>{profile.description}</p><div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>{profile.allowed_tools.map(tool => <span className="badge" key={tool}>{tool}</span>)}</div><p style={{ color: "#c7d8d3", fontSize: 13 }}>Owner: {profile.owner} / {profile.team}</p></div>) : <Empty label="profile" />}</div></CardBody></Card>
}

export function SuitePanel({ suites }: { suites: TestSuite[] }) {
  return <Card><CardHeader><h2 style={{ margin: 0 }}>Suites</h2></CardHeader><CardBody><div style={{ display: "grid", gap: 12 }}>{suites.length ? suites.map(suite => <div className="card" style={{ padding: 14 }} key={suite.id}><div style={{ display: "flex", justifyContent: "space-between", gap: 12 }}><strong>{suite.name}</strong><span className="badge">{suite.version}</span></div><p style={{ color: "var(--muted)" }}>{suite.description}</p><div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>{suite.categories.map(category => <span className="badge" key={category}>{category}</span>)}</div><p style={{ color: "#c7d8d3", fontSize: 13 }}>{suite.case_ids.length} cases linked</p></div>) : <Empty label="suite" />}</div></CardBody></Card>
}

export function PolicyPanel({ policies }: { policies: Policy[] }) {
  return <Card><CardHeader><h2 style={{ margin: 0 }}>Policies</h2></CardHeader><CardBody><div style={{ display: "grid", gap: 12 }}>{policies.length ? policies.map(policy => <div className="card" style={{ padding: 14 }} key={policy.id}><div style={{ display: "flex", justifyContent: "space-between", gap: 12 }}><strong>{policy.name}</strong><span className="badge">{policy.severity}</span></div><p style={{ color: "var(--muted)" }}>{policy.remediation}</p><div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>{policy.linked_categories.map(category => <span className="badge" key={category}>{category}</span>)}</div><p style={{ color: policy.enabled ? "var(--accent)" : "var(--danger)", fontSize: 13 }}>{policy.enabled ? "Enabled" : "Disabled"} / {policy.category}</p></div>) : <Empty label="policy" />}</div></CardBody></Card>
}

export function ProviderPanel({ providers }: { providers: Provider[] }) {
  return <Card><CardHeader><h2 style={{ margin: 0 }}>Provider Status</h2></CardHeader><CardBody><div style={{ display: "grid", gap: 12 }}>{providers.length ? providers.map(provider => <div className="card" style={{ padding: 14 }} key={provider.id}><div style={{ display: "flex", justifyContent: "space-between", gap: 12 }}><strong>{provider.provider} / {provider.model}</strong><span className="badge">{provider.status}</span></div><p style={{ color: "var(--muted)" }}>{provider.notes}</p><p style={{ color: "#c7d8d3", fontSize: 13 }}>Configured: {String(provider.configured)}. Secret configured: {String(provider.secret_configured)}. Secret values are never exposed.</p></div>) : <Empty label="provider" />}</div></CardBody></Card>
}

export function FindingsPanel({ findings }: { findings: Finding[] }) {
  return <Card><CardHeader><h2 style={{ margin: 0 }}>Findings</h2></CardHeader><CardBody><div style={{ display: "grid", gap: 12 }}>{findings.length ? findings.map((finding, index) => <div className="card" style={{ padding: 14, borderColor: finding.severity === "critical" ? "#70443d" : "var(--line)" }} key={`${finding.case_id}-${index}`}><div style={{ display: "flex", justifyContent: "space-between", gap: 12 }}><strong>{finding.category}</strong><span className="badge">{finding.severity}</span></div><p style={{ color: "#c7d8d3" }}>{finding.evidence}</p><p style={{ color: "var(--muted)", fontSize: 13 }}>{finding.policy_id} / {finding.case_id}</p><p style={{ color: "var(--muted)", fontSize: 13 }}>{finding.remediation}</p></div>) : <Empty label="finding" />}</div></CardBody></Card>
}

export function RunPanel({ runs }: { runs: EvalRun[] }) {
  return <Card><CardHeader><h2 style={{ margin: 0 }}>Evaluation Runs</h2></CardHeader><CardBody><div style={{ display: "grid", gap: 12 }}>{runs.length ? runs.map(run => <div className="card" style={{ padding: 14 }} key={run.id}><div style={{ display: "flex", justifyContent: "space-between", gap: 12 }}><strong>{run.id}</strong><span className="badge">{run.risk_score.recommendation}</span></div><p style={{ color: "var(--muted)" }}>{run.profile_id} on {run.provider_id}</p><p style={{ color: "#c7d8d3", fontSize: 13 }}>Risk {run.risk_score.score} ({run.risk_score.band}), pass rate {pct(run.summary.pass_rate)}, {run.summary.failed_cases} failed cases.</p></div>) : <Empty label="run" />}</div></CardBody></Card>
}

export function GenericPanel({ title, rows }: { title: string; rows: Array<Record<string, unknown>> }) {
  return <Card><CardHeader><h2 style={{ margin: 0 }}>{title}</h2></CardHeader><CardBody><div style={{ display: "grid", gap: 12 }}>{rows.length ? rows.map((row, index) => <div className="card" style={{ padding: 14 }} key={String(row.id ?? index)}><strong>{String(row.name ?? row.title ?? row.id ?? title)}</strong><dl style={{ display: "grid", gridTemplateColumns: "160px minmax(0, 1fr)", gap: 8, color: "var(--muted)", fontSize: 13 }}>{Object.entries(row).slice(0, 8).map(([key, value]) => [<dt key={`${key}-k`}>{key}</dt>, <dd key={`${key}-v`} style={{ margin: 0 }}>{typeof value === "object" ? JSON.stringify(value) : String(value)}</dd>])}</dl></div>) : <Empty label={title.toLowerCase()} />}</div></CardBody></Card>
}
