import { apiGet } from '@/client/api/http'
import type { AppProfile, EvalRun, Provider, TestSuite } from '@/client/api/types'
import { EvalWorkspaceScreen } from '@/components/eval-workspace/workspace-screen'
export default async function EvalRuns(){const [runs,profiles,suites,providers]=await Promise.all([apiGet<EvalRun[]>('/api/v1/evals').catch(()=>[]),apiGet<AppProfile[]>('/api/v1/app-profiles').catch(()=>[]),apiGet<TestSuite[]>('/api/v1/test-suites').catch(()=>[]),apiGet<Provider[]>('/api/v1/providers').catch(()=>[])]);return <EvalWorkspaceScreen initialRun={runs[0] ?? null} profiles={profiles} suites={suites} providers={providers}/>}
