#!/usr/bin/env python3
"""Public synthetic demo of an evidence-grounded Digital Workforce workflow.

This separately authored example uses only the Python standard library.
It is deterministic, makes no network requests, and calls no AI provider.
"""
import argparse
import json

WORKSPACE = "demo-workspace"
TASK = "Draft an inventory exception brief"
ROUTE = {"provider": "mock-analyst", "required_units": 2}

# Fictional evidence only. The third record belongs to another demo workspace.
RECORDS = (
    {"id": "SYN-001", "workspace": WORKSPACE, "item": "Packing sleeves",
     "stock": 12, "threshold": 20, "lead_days": None},
    {"id": "SYN-002", "workspace": WORKSPACE, "item": "Label rolls",
     "stock": 64, "threshold": 50, "lead_days": 5},
    {"id": "SYN-003", "workspace": "other-demo-workspace", "item": "Sample cartons",
     "stock": 5, "threshold": 30, "lead_days": 3},
)


def run_demo(budget=3):
    """Return a synthetic report or a bounded no-draft result."""
    if budget < 0:
        raise ValueError("The simulated budget must be non-negative.")

    scoped = [record for record in RECORDS if record["workspace"] == WORKSPACE]
    result = {
        "task": TASK,
        "workspace": WORKSPACE,
        "included_evidence": len(scoped),
        "excluded_evidence": len(RECORDS) - len(scoped),
        "route": {
            "provider": ROUTE["provider"],
            "simulated_units_required": ROUTE["required_units"],
            "simulated_units_used": 0,
            "simulated_budget": budget,
        },
        "workflow": ["RECEIVED", "EVIDENCE_SCOPED"],
        "state": "RECEIVED",
        "draft": [],
        "human_review_required": True,
        "external_actions": 0,
    }

    if budget < ROUTE["required_units"]:
        result["workflow"].append("BUDGET_BLOCKED")
        result["state"] = "BUDGET_BLOCKED"
        return result

    result["route"]["simulated_units_used"] = ROUTE["required_units"]
    for record in scoped:
        shortage = max(0, record["threshold"] - record["stock"])
        assessment = f"short by {shortage}" if shortage else "no shortage"
        finding = (
            f'{record["item"]}: {record["stock"]} in stock vs '
            f'threshold {record["threshold"]} ({assessment}).'
        )
        if shortage and record["lead_days"] is None:
            note = "Supplier lead time is missing; verify it before placing any order."
        elif shortage:
            note = f'Supplier lead time: {record["lead_days"]} days. Review replenishment.'
        else:
            note = "No replenishment exception in this sample."

        result["draft"].append({
            "evidence_id": record["id"],
            "finding": finding,
            "review_note": note,
        })

    result["workflow"].extend(["DRAFTED", "REVIEW_PENDING"])
    result["state"] = "REVIEW_PENDING"
    return result


def format_report(result):
    route = result["route"]
    lines = [
        "Digital Workforce | public offline demo",
        f'Task: {result["task"]}',
        f'Evidence scope: {result["workspace"]} | '
        f'{result["included_evidence"]} included, {result["excluded_evidence"]} excluded',
        f'Route: {route["provider"]} | simulated units '
        f'{route["simulated_units_used"]}/{route["simulated_budget"]}',
        "Workflow: " + " -> ".join(result["workflow"]),
    ]

    if result["state"] == "BUDGET_BLOCKED":
        lines.append(
            f'No draft produced: the mock route requires {route["simulated_units_required"]} units.'
        )
    else:
        lines.append("Draft:")
        for item in result["draft"]:
            lines.append(f'- {item["evidence_id"]} | {item["finding"]}')
            lines.append(f'  Review note: {item["review_note"]}')
        lines.append("Review: Required. This is a draft, not an executed decision.")

    lines.append("External actions performed: 0")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=int, default=3,
                        help="Fictional route budget in units (default: 3).")
    parser.add_argument("--json", action="store_true", help="Print the structured result.")
    args = parser.parse_args()
    if args.budget < 0:
        parser.error("--budget must be non-negative")
    result = run_demo(args.budget)
    print(json.dumps(result, indent=2) if args.json else format_report(result))


if __name__ == "__main__":
    main()
