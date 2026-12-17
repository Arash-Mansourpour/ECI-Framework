# Public Architecture

This document describes the public-facing architecture of ECI Framework. It is
an engineering model, not a claim that every research component is production
ready.

## Design goal

ECI separates **generation** from **acceptance**. A model, agent, or tool may
propose a result, but promotion requires evidence that can be checked outside
the producing component.

```text
┌────────────────────────────┐
│ Human direction & limits   │
└──────────────┬─────────────┘
               │
┌──────────────▼─────────────┐
│ Problem & baseline         │
└──────────────┬─────────────┘
               │
┌──────────────▼─────────────┐
│ Candidate method / agent   │
└──────────────┬─────────────┘
               │
┌──────────────▼─────────────┐
│ Deterministic validators   │
└──────────────┬─────────────┘
               │
┌──────────────▼─────────────┐
│ Unseen tests & review      │
└──────────────┬─────────────┘
               │
       ┌───────┴────────┐
       │                │
┌──────▼──────┐  ┌──────▼──────────────┐
│ Promote     │  │ Reject / regression │
└─────────────┘  └─────────────────────┘
```

## Layers

### 1. Direction and authority

Human-set goals, permissions, budgets, and stop conditions bound the system.
Automation may recommend expansion; it does not grant itself new authority.

### 2. Problem definition

Work begins with a measurable problem and a baseline. Without a baseline, an
improvement claim cannot be evaluated.

### 3. Candidate generation

Models, agents, algorithms, and deterministic tools may produce candidate
solutions. Fluency and confidence are not evidence.

### 4. Deterministic validation

Schemas, invariants, unit tests, property checks, and fail-closed gates reject
malformed or unsafe candidates before qualitative review.

### 5. Independent evaluation

Evaluation uses unseen cases where possible. The producer is not the final
judge of its own work.

### 6. Memory and regression

Failures are converted into durable regression cases. A lesson that exists only
in a chat transcript is not treated as learned.

### 7. Promotion or rejection

A component is promoted only within the scope actually tested. Rejection is a
valid research result when it prevents a false capability claim.

## Public/private boundary

The public repository contains research code, documentation, synthetic demos,
and tests. Private operational systems and data remain outside this repository.

That separation protects:

- people and customers;
- credentials and infrastructure;
- unpublished strategy;
- the integrity of evaluation data.

## Known limits

- Synthetic tests prove rule consistency, not real-world effectiveness.
- Correlated judges are not independent minds.
- A passing gate means "reviewable under stated conditions", not "true".
- Research prototypes require separate security, reliability, and product
  validation before production use.
