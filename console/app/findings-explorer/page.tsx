import { apiGet } from "@/client/api/http"
import type { Finding } from "@/client/api/types"
import { FindingsExplorerScreen } from "@/components/findings/findings-explorer-screen"

export default async function FindingsExplorer() {
  const findings = await apiGet<Finding[]>("/api/v1/findings").catch(() => [])
  return <FindingsExplorerScreen findings={findings} />
}
