import { z } from 'zod'
export const evalRunSchema = z.object({ profile_id: z.string().min(1), suite_ids: z.array(z.string()).min(1), provider_id: z.string().default('provider-mock') })
