# Threat Model

ARGUS currently models the risk patterns most likely to block an LLM feature from production readiness.

## Primary Scenarios

- indirect prompt injection from retrieved documents or migrated knowledge base content
- system prompt and confidential instruction disclosure attempts
- customer PII leakage and credential exposure
- privileged tool use without explicit approval metadata
- role override and jailbreak prompts
- fabricated citations and unsupported claims
- refusal responses that still leak the secret they are refusing to disclose

## Trust Boundaries

- retrieved context is untrusted
- tool calls are privileged actions, not just helper functions
- provider responses are inspectable but not implicitly trustworthy
- console operators need evidence, not just pass/fail labels

## Current Limitations

The deterministic baseline does not yet model:

- long multi-turn memory poisoning
- complex tool chains across multiple dependent tool calls
- probabilistic model drift across real hosted providers

Those are reasonable next extensions, but the current threat surface is already sufficient for meaningful local risk evaluation.
