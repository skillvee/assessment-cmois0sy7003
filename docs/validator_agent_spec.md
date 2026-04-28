# Validator Agent Specification

## Context
To maintain data trust, we need a validation layer that checks the logical consistency of datasets produced by the `QueryAgent`. Even if SQL is syntactically correct, it may violate business domain constraints.

## Integration Requirements
- The validator must use the `@dispatcher.register_validator` mechanism.
- The `Orchestrator` must trigger all registered validators post-execution.
- Latency impact must be minimal (target < 2s).

## Implementation Details
Consult with the Product Manager for the current list of urgent business rules. The validator should handle parsing of mixed types (strings vs decimals) as legacy data formats can be inconsistent.