# LLM Reliability & Refusal Engine

A deterministic, rule-based engine that decides **whether an LLM should answer, warn, or refuse** a user query *before* generating a response.

This project focuses on **AI reliability, safety, and auditability**, not on UI, chatbots, or prompt engineering.

---

## Problem Statement

Large Language Models often:
- answer questions built on **false assumptions**
- provide **outdated information** confidently
- hallucinate precise details when uncertain

Most systems detect these issues *after* the response — if at all.

**This project solves the problem before the model answers.**

---

## What This Engine Does

Given a user query, the engine evaluates:

### 1. Query Risk
- false premises
- absolute or extreme claims
- ambiguous intent

### 2. Temporal Drift Risk
- time-sensitive wording (e.g., *current*, *latest*)
- domains where outdated knowledge is risky
- missing time anchors

### 3. Hallucination Risk
- over-specific numeric demands
- strong certainty language
- ungrounded named entities

Based on these signals, it produces one of three decisions:

| Decision | Meaning |
|--------|--------|
| `ALLOW` | Safe to answer |
| `ALLOW_WITH_WARNING` | Answer with caution |
| `REFUSE` | Do not answer due to high risk |

All decisions are **deterministic, explainable, and auditable**.

---

## Design Philosophy

- Deterministic over probabilistic
- Rules before ML
- Decisions over answers
- Logs over looks

This is an **engine**, not a chatbot.

---

## Architecture Overview


Each stage has a single responsibility, making the system auditable and extensible.

---

## Core Components

### `core/query_risk.py`
Detects risky question framing such as false premises, absolute claims, and ambiguous intent.  
Does not verify facts — only detects assumption risk.

### `core/temporal_drift.py`
Detects time-sensitive queries and missing temporal anchors that may cause outdated responses.

### `core/hallucination.py`
Detects patterns that commonly force LLMs to fabricate information, such as exact numeric demands or ungrounded entities.

### `metrics/scores.py`
Aggregates all risk signals into a unified, auditable risk report and computes combined risk.

### `core/policy.py`
Applies explicit thresholds to decide whether a query should be allowed, warned, or refused.

### `main.py`
CLI entry point that accepts a query and prints:
- decision
- reason codes
- pretty-printed risk scores

---


