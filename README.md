# Digital Workforce

**Public builder showcase · Evidence-aware AI-assisted business workflows**

Digital Workforce is an independent project exploring how digital workers can support everyday business operations with clear evidence, bounded execution, and human review.

This repository is a deliberately small, reproducible **public demonstration**, authored separately from the private project. It shows the workflow concept using fictional records and a deterministic mock analyst.

## The problem

An AI-assisted worker should do more than produce a fluent answer. In a business workflow, its output needs a clear source, an explicit account of missing information, a bounded execution budget, and a reviewable result.

The goal is to make AI assistance useful without silently turning a draft into an external action.

## What this public demo demonstrates

The example prepares an inventory exception brief from synthetic records.

| Step | Behavior in the demo |
| --- | --- |
| Receive a task | Create a clearly named business task. |
| Scope evidence | Include records for the selected fictional workspace and exclude unrelated records. |
| Check the route budget | Use a mock analyst only when its fictional cost fits the supplied budget. |
| Prepare a draft | Calculate stock exceptions, retain evidence references, and flag missing supplier information. |
| Request review | Return a review-pending draft rather than executing an order or sending a message. |

```mermaid
flowchart TD
    A[Receive business task] --> B[Scope synthetic evidence]
    B --> C{Mock budget sufficient?}
    C -->|Yes| D[Prepare traceable draft]
    C -->|No| E[Stop without a draft]
    D --> F[Human review pending]
```

## Try it locally

The [demo implementation](demo.py) uses only the Python standard library. No API key, account, external service, or additional dependency is required.

```sh
git clone https://github.com/johnnyrongxu-cmd/johnny-AI-Git.git
cd johnny-AI-Git
python3 demo.py
```

Generate a machine-readable result, or demonstrate the budget-stop behavior:

```sh
python3 demo.py --json
python3 demo.py --budget 1
```

### Example output

```text
Digital Workforce | public offline demo
Task: Draft an inventory exception brief
Evidence scope: demo-workspace | 2 included, 1 excluded
Route: mock-analyst | simulated units 2/3
Workflow: RECEIVED -> EVIDENCE_SCOPED -> DRAFTED -> REVIEW_PENDING
Draft:
- SYN-001 | Packing sleeves: 12 in stock vs threshold 20 (short by 8).
  Review note: Supplier lead time is missing; verify it before placing any order.
- SYN-002 | Label rolls: 64 in stock vs threshold 50 (no shortage).
  Review note: No replenishment exception in this sample.
Review: Required. This is a draft, not an executed decision.
External actions performed: 0
```

The public example has been run locally. Its normal-draft, synthetic-workspace filtering, missing-evidence, and insufficient-budget paths were checked.

## Exploring Grok

A next step is to evaluate Grok as a real model provider for evidence-grounded business drafts. This could include measuring factual consistency, quality on synthetic cases, latency, and usage cost while retaining an explicit human-review step.

**Grok is not integrated in this example.** The mock analyst is rule-based, and the simulated budget units are not real API prices.

## Scope and privacy

- All records, amounts, workspace names, and identifiers in the demo are fictional.
- The workspace filter is illustrative, not a production authentication or isolation mechanism.
- The example calls no AI model and performs no external actions.
- This public repository contains only the independently authored showcase and demonstration, not private project source code or internal development materials.
- It is a reproducible prototype illustration, not a claim of a production-ready digital worker.

---

Public project showcase by [johnnyrongxu-cmd](https://github.com/johnnyrongxu-cmd).
