# LLM Reliability & Refusal Engine — Architecture

## Overview

Modern Large Language Models (LLMs) are powerful but unreliable when faced with:
- false assumptions
- ambiguous intent
- outdated information
- queries that pressure the model into fabricating details

This project implements a **deterministic, rule-based reliability engine** that evaluates a user query *before* it is sent to an LLM and decides whether the model should:
- answer normally
- answer with a warning
- refuse to answer

The system is designed as a **pre-response safety layer**, not a chatbot or UI application.

---

## High-Level Design

The engine follows a strict pipeline:


Each stage has a **single responsibility**, making the system auditable, testable, and extensible.

---

## Core Components

### 1. Query Risk Analyzer (`core/query_risk.py`)
Detects risks inherent in how a question is framed:
- false premises
- absolute or extreme claims
- ambiguous or underspecified intent

This module does **not** verify facts.  
It only detects *assumptive structure* in queries.

---

### 2. Temporal Drift Detector (`core/temporal_drift.py`)
Identifies queries that are sensitive to time:
- use of terms like *current*, *latest*, *today*
- domains such as laws, rankings, prices
- absence of explicit time anchors (e.g., year)

This prevents confident but outdated responses.

---

### 3. Hallucination Risk Analyzer (`core/hallucination.py`)
Detects patterns that commonly force LLMs to fabricate:
- over-specific numeric demands
- strong certainty language
- ungrounded named entities

This module is the primary driver for **hard refusals**.

---

### 4. Metrics Layer (`metrics/scores.py`)
Aggregates outputs from all detection modules into a **unified risk report**.

Responsibilities:
- standardize score structure
- compute combined risk
- ensure consistency for logging and auditing

No policy decisions are made here.

---

### 5. Policy Engine (`core/policy.py`)
The central decision-making component.

It:
- applies explicit thresholds
- escalates risk conservatively
- produces a final decision with clear reason codes

All decisions are deterministic and explainable.

---

### 6. CLI Entry Point (`main.py`)
A minimal command-line interface that:
- accepts a query
- runs the policy engine
- prints decisions, reasons, and scores

No UI or chatbot logic is included by design.

---

## Design Properties

- **Deterministic**: Same input always yields the same output
- **Auditable**: Every decision includes explicit reasons and scores
- **Composable**: Each module can be tested independently
- **Extensible**: New risk detectors can be added without refactoring core logic

---

## Non-Goals

This system intentionally excludes:
- LLM-based scoring
- probabilistic models
- UI frameworks
- retrieval or generation logic

The focus is **decision quality**, not response generation.
