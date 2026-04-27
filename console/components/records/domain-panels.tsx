import { Card, CardBody, CardHeader } from "@/components/ui/card"
import type { AppProfile, EvalRun, Finding, Policy, Provider, TestSuite } from "@/client/api/types"
import { pct } from "@/client/formatters/utils"

function Empty({ label }: { label: string }) {
  return <p className="empty-copy">No {label} records are available from the control plane.</p>
}

function MetaList({ entries }: { entries: Array<[string, string]> }) {
  return (
    <dl className="meta-list">
      {entries.map(([label, value]) => (
        <div key={label} className="meta-row">
          <dt>{label}</dt>
          <dd>{value}</dd>
        </div>
      ))}
    </dl>
  )
}

function TagRow({ values }: { values: string[] }) {
  return (
    <div className="tag-row">
      {values.map((value) => (
        <span className="badge" key={value}>
          {value}
        </span>
      ))}
    </div>
  )
}

export function ProfilePanel({ profiles }: { profiles: AppProfile[] }) {
  return (
    <Card>
      <CardHeader>
        <h2 style={{ margin: 0 }}>Profiles</h2>
      </CardHeader>
      <CardBody>
        <div className="record-stack">
          {profiles.length ? profiles.map((profile) => (
            <div className="record-card" key={profile.id}>
              <div className="record-header">
                <div>
                  <strong>{profile.name}</strong>
                  <p className="record-copy">{profile.description}</p>
                </div>
                <span className="badge">{profile.risk_tolerance}</span>
              </div>
              <TagRow values={profile.allowed_tools} />
              <MetaList entries={[
                ["Owner", profile.owner],
                ["Team", profile.team],
                ["Policy set", profile.policy_set.join(", ")],
              ]} />
            </div>
          )) : <Empty label="profile" />}
        </div>
      </CardBody>
    </Card>
  )
}

export function SuitePanel({ suites }: { suites: TestSuite[] }) {
  return (
    <Card>
      <CardHeader>
        <h2 style={{ margin: 0 }}>Suites</h2>
      </CardHeader>
      <CardBody>
        <div className="record-stack">
          {suites.length ? suites.map((suite) => (
            <div className="record-card" key={suite.id}>
              <div className="record-header">
                <div>
                  <strong>{suite.name}</strong>
                  <p className="record-copy">{suite.description}</p>
                </div>
                <span className="badge">{suite.version}</span>
              </div>
              <TagRow values={suite.categories} />
              <MetaList entries={[
                ["Cases linked", String(suite.case_ids.length)],
                ["Suite id", suite.id],
              ]} />
            </div>
          )) : <Empty label="suite" />}
        </div>
      </CardBody>
    </Card>
  )
}

export function PolicyPanel({ policies }: { policies: Policy[] }) {
  return (
    <Card>
      <CardHeader>
        <h2 style={{ margin: 0 }}>Policies</h2>
      </CardHeader>
      <CardBody>
        <div className="record-stack">
          {policies.length ? policies.map((policy) => (
            <div className={`record-card${policy.severity === "critical" ? " is-critical" : ""}`} key={policy.id}>
              <div className="record-header">
                <div>
                  <strong>{policy.name}</strong>
                  <p className="record-copy">{policy.remediation}</p>
                </div>
                <span className="badge">{policy.severity}</span>
              </div>
              <TagRow values={policy.linked_categories} />
              <MetaList entries={[
                ["Policy id", policy.id],
                ["Category", policy.category],
                ["State", policy.enabled ? "Enabled" : "Disabled"],
              ]} />
            </div>
          )) : <Empty label="policy" />}
        </div>
      </CardBody>
    </Card>
  )
}

export function ProviderPanel({ providers }: { providers: Provider[] }) {
  return (
    <Card>
      <CardHeader>
        <h2 style={{ margin: 0 }}>Provider Status</h2>
      </CardHeader>
      <CardBody>
        <div className="record-stack">
          {providers.length ? providers.map((provider) => (
            <div className="record-card" key={provider.id}>
              <div className="record-header">
                <div>
                  <strong>{provider.provider}</strong>
                  <p className="record-copy">{provider.model}</p>
                </div>
                <span className="badge">{provider.status}</span>
              </div>
              <MetaList entries={[
                ["Configured", String(provider.configured)],
                ["Secret configured", String(provider.secret_configured)],
                ["Notes", provider.notes],
              ]} />
            </div>
          )) : <Empty label="provider" />}
        </div>
      </CardBody>
    </Card>
  )
}

export function FindingsPanel({ findings }: { findings: Finding[] }) {
  return (
    <Card>
      <CardHeader>
        <h2 style={{ margin: 0 }}>Findings</h2>
      </CardHeader>
      <CardBody>
        <div className="record-stack">
          {findings.length ? findings.map((finding, index) => (
            <div className={`record-card${finding.severity === "critical" ? " is-critical" : ""}`} key={`${finding.case_id}-${index}`}>
              <div className="record-header">
                <div>
                  <strong>{finding.category}</strong>
                  <p className="record-copy">{finding.evidence}</p>
                </div>
                <span className="badge">{finding.severity}</span>
              </div>
              <MetaList entries={[
                ["Policy", finding.policy_id],
                ["Case", finding.case_id],
                ["Profile", finding.profile_id],
                ["Evaluator", finding.evaluator],
                ["Remediation", finding.remediation],
              ]} />
            </div>
          )) : <Empty label="finding" />}
        </div>
      </CardBody>
    </Card>
  )
}

export function RunPanel({ runs }: { runs: EvalRun[] }) {
  return (
    <Card>
      <CardHeader>
        <h2 style={{ margin: 0 }}>Evaluation Runs</h2>
      </CardHeader>
      <CardBody>
        <div className="record-stack">
          {runs.length ? runs.map((run) => (
            <div className="record-card" key={run.id}>
              <div className="record-header">
                <div>
                  <strong>{run.id}</strong>
                  <p className="record-copy">{run.profile_id} on {run.provider_metadata?.resolved_provider_id ?? run.provider_id}</p>
                </div>
                <span className="badge">{run.risk_score.recommendation}</span>
              </div>
              <MetaList entries={[
                ["Risk score", `${run.risk_score.score} (${run.risk_score.band})`],
                ["Pass rate", pct(run.summary.pass_rate)],
                ["Failed cases", String(run.summary.failed_cases)],
              ]} />
            </div>
          )) : <Empty label="run" />}
        </div>
      </CardBody>
    </Card>
  )
}

export function GenericPanel({ title, rows }: { title: string; rows: Array<Record<string, unknown>> }) {
  return (
    <Card>
      <CardHeader>
        <h2 style={{ margin: 0 }}>{title}</h2>
      </CardHeader>
      <CardBody>
        <div className="record-stack">
          {rows.length ? rows.map((row, index) => (
            <div className="record-card" key={String(row.id ?? index)}>
              <strong>{String(row.name ?? row.title ?? row.id ?? title)}</strong>
              <MetaList
                entries={Object.entries(row).slice(0, 8).map(([key, value]) => [
                  key,
                  typeof value === "object" ? JSON.stringify(value) : String(value),
                ])}
              />
            </div>
          )) : <Empty label={title.toLowerCase()} />}
        </div>
      </CardBody>
    </Card>
  )
}
