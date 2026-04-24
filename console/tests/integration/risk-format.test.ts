import { describe, expect, it } from 'vitest'
import { riskColor } from '../../client/risk/scoring'
describe('riskColor',()=>{it('marks high risk with warning color',()=>{expect(riskColor(60)).toBe('#ffcf6b')})})
