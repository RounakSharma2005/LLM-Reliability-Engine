# Design Decisions & Rationale

This document explains the key architectural and engineering decisions behind the LLM Reliability & Refusal Engine.

---

## Why Deterministic Rules Instead of LLM-Based Scoring?

LLMs are themselves:
- non-deterministic
- difficult to audit
- prone to subtle drift

Using an LLM to judge another LLM introduces:
- circular reasoning
- reproducibility issues
- compliance challenges

For a safety-critical layer, **predictability and explainability** are more valuable than raw flexibility.

---

## Why Refusal Is a First-Class Outcome

Most AI systems optimize for answering as many questions as possible.

This engine optimizes for:
> *Answering only when it is responsible to do so.*

Refusal is treated as a **correct outcome**, not a failure, especially when:
- the query contains a false premise
- hallucination risk is high
- temporal uncertainty is severe

This aligns with real-world AI safety practices.

---

## Why No UI or Chatbot in v1?

UI elements:
- obscure core logic
- encourage feature creep
- distract from evaluation quality

This project is an **engine**, not a product.

By keeping v1 headless:
- the system remains testable
- the policy logic is easier to review
- future integrations remain flexible

---

## Why Separate Metrics from Policy?

Metrics answer:
> *What risks exist?*

Policy answers:
> *What should we do about them?*

Separating these concerns:
- avoids tangled logic
- enables independent tuning
- improves long-term maintainability

This mirrors real infrastructure systems where measurement and decision-making are distinct layers.

---

## Why Explicit Thresholds Instead of Learned Weights?

Explicit thresholds:
- are transparent
- can be documented and justified
- behave consistently across environments

They also make the system suitable for:
- compliance review
- academic evaluation
- open-source collaboration

---

## Why Start with Rules Before ML?

Rules provide:
- a baseline of correctness
- clear failure modes
- interpretable behavior

Future versions may experiment with learned scorers, but only **after**:
- deterministic behavior is established
- test coverage is strong
- policy boundaries are well-understood

---

## Intended Extensions (Out of Scope for v1)

- Plugin-based risk detectors
- Benchmarking against real failure cases
- Optional LLM-assisted advisory scoring (non-decision-making)
- Integration as a middleware service

These are deliberately postponed to preserve v1 clarity.

---

## Final Principle

This project prioritizes:

**Decisions over answers.  
Reliability over novelty.  
Clarity over cleverness.**

That philosophy guides every design choice.
