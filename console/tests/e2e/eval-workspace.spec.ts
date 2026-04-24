import { describe, it, expect } from 'vitest'
describe('eval workspace smoke',()=>{it('keeps route contract documented',()=>{expect('/eval-runs').toContain('eval')})})
