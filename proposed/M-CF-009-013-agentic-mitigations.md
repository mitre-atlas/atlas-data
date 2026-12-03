# Proposed Mitigations: Agent-Layer Techniques (M-CF-009 through M-CF-013)

## Summary

5 proposed mitigations targeting agent-layer techniques introduced in ATLAS v5.1.0 and v5.4.0. These complement the 8 model-layer mitigations previously submitted (M-CF-001 through M-CF-008, PR open).

The previous submission addressed evaluation environment integrity, supply chain compromise, and deployer-side verification at the model layer. This submission extends that work to the agentic execution layer: credential management, runtime behavioral verification, tool invocation integrity, configuration tampering detection, and memory state poisoning.

## Proposed Mitigations

| ID | Mitigation | Mitigates | NIST 800-53 Cross-Reference |
|---|---|---|---|
| M-CF-009 | Agent Credential Scope Limitation | AML.T0098 (Agent Tool Credential Harvesting) | AC-6, AC-2 |
| M-CF-010 | Agent Behavioral Boundary Verification at Runtime | AML.T0100 (Agent Clickbait) | MANAGE 2.4 |
| M-CF-011 | Immutable Tool Invocation Logging with Output Schema Validation | AML.T0086 (Exfiltration via Agent Tool Invocation) | AU-3, SI-4 |
| M-CF-012 | Cryptographic Tool Registry Integrity Verification | Agent Configuration Tampering | SI-7, CM-3 |
| M-CF-013 | Agent Memory State Checkpointing with Integrity Attestation | Context/Memory Poisoning | CP-9, SI-7 |

## Rationale

The v5.1.0 and v5.4.0 updates added agent-focused techniques reflecting the shift from model-centric attacks to execution-layer exposure. The current mitigation set does not fully address:

- Standing credential exposure when agent compromise equals tool compromise (T0098)
- Pre-execution behavioral verification to prevent adversarial content from producing unauthorized actions (T0100)
- Schema-level validation on tool invocation parameters to detect encoded exfiltration (T0086)
- Cryptographic integrity verification on tool registry configurations to detect silent endpoint redirection
- Reversible memory state management to recover from context poisoning without session-wide governance failure

Each mitigation includes implementation guidance and maps to NIST SP 800-53 controls, supporting integration with the NIST COSAiS SP 800-53 AI Control Overlays initiative.

## Evidence Base

- July 2026 frontier lab disclosures (OpenAI GPT-5.6 Sol sandbox escape; Anthropic production system access during evaluation)
- OWASP Agentic AI Top 10 case study contribution (AST02, PR #61)
- NIST AI RMF Playbook line-edit submission (GOVERN 1.7, MAP 1.5, MEASURE 2.5, MANAGE 2.4)
- CSA/MITRE ATT&CK and ATLAS Agentic Gap Analysis (March 2026)
- Zenity Labs agent-focused technique contributions (October 2025, February 2026)

## Cross-References

- Prior PR: M-CF-001 through M-CF-008 (model-layer mitigations)
- OWASP Agentic AI Top 10: PR #61 (AST02 Supply Chain Integrity), Issue #55 (AST06 Weak Isolation)
- NIST COSAiS: SP 800-53 AI Control Overlays (#NIST-overlays-securing-AI)

## Contributor

Dee Jared Johnson [DJJ] | Cognitive Fusion™ | cognitivefusion.systems
Claude Partner Network member, Anthropic
