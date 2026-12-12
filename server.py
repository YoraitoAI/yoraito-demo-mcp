"""Hosted, synthetic-data Yoraito demo MCP server.

Read-only tools over one invented company. No client data, no file access and no writes. The real
Yoraito tools run locally; this endpoint exists so hosted clients can try the shape of the tools.
"""

from __future__ import annotations

import os

from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations
from starlette.responses import JSONResponse
from starlette.routing import Route

from demo_data import BANK, CAP_TABLE, CLOSE_TASKS, COMPANY, FLUX, MODEL_DIFF, TRIAL_BALANCE

INSTRUCTIONS = """\
Yoraito demo: a read-only, synthetic finance workspace for one invented company, Aster Demo Ltd.

Every figure is invented. There is no client data, no file access and no ability to change anything.
Use these tools to try the shape of the Yoraito finance tools. The real tools (Model Diff, Sync,
Reporting, Tax, Recon, Cap Table and Expenses) run on the user's computer from https://yoraito.ai/labs.

When you quote a number, quote the tool result exactly. Say that the data is synthetic.
"""

READ = ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True,
                       open_world_hint=False)

server = MCPServer(
    name="yoraito-demo",
    title="Yoraito Demo",
    instructions=INSTRUCTIONS,
    version="0.1.0",
)


@server.tool(name="demo_company", title="Demo company", annotations=READ)
def demo_company() -> dict:
    """The demo company, period, currency, entities and the synthetic-data notice."""
    return COMPANY


@server.tool(name="demo_close_status", title="Close status", annotations=READ)
def demo_close_status() -> dict:
    """The month-end close task list with owner, status, due date and exception count."""
    counts: dict[str, int] = {}
    for task in CLOSE_TASKS:
        counts[task["status"]] = counts.get(task["status"], 0) + 1
    return {
        "company": COMPANY["name"],
        "period": COMPANY["period"],
        "tasks": CLOSE_TASKS,
        "counts": counts,
        "total_exceptions": sum(t["exceptions"] for t in CLOSE_TASKS),
    }


@server.tool(name="demo_trial_balance", title="Trial balance", annotations=READ)
def demo_trial_balance(entity: str | None = None) -> dict:
    """The trial balance, optionally for one entity (Aster US, Aster UK). Debits must equal credits."""
    rows = [r for r in TRIAL_BALANCE if entity is None or r["entity"] == entity]
    debit = sum(r["debit"] for r in rows)
    credit = sum(r["credit"] for r in rows)
    return {
        "company": COMPANY["name"],
        "period": COMPANY["period"],
        "entity": entity or "Group",
        "currency": COMPANY["currency"],
        "rows": rows,
        "total_debit": debit,
        "total_credit": credit,
        "balanced": debit == credit,
    }


@server.tool(name="demo_bank_reconciliation", title="Bank reconciliation", annotations=READ)
def demo_bank_reconciliation() -> dict:
    """Bank statement vs GL: matched items, unmatched items and the reconciling difference."""
    return {
        "company": COMPANY["name"],
        "period": COMPANY["period"],
        "bank_balance": BANK["bank_balance"],
        "gl_balance": BANK["gl_balance"],
        "difference": BANK["bank_balance"] - BANK["gl_balance"],
        "matched_count": len(BANK["matched"]),
        "matched_total": sum(i["amount"] for i in BANK["matched"]),
        "unmatched": BANK["unmatched"],
        "unmatched_count": len(BANK["unmatched"]),
        "reconciled": BANK["bank_balance"] - BANK["gl_balance"]
        == sum(i["amount"] for i in BANK["unmatched"]),
    }


@server.tool(name="demo_flux_analysis", title="Flux analysis", annotations=READ)
def demo_flux_analysis() -> dict:
    """Current vs prior period by P&L line, with the variance and a plain-English explanation."""
    rows = []
    for item in FLUX:
        variance = item["current"] - item["prior"]
        pct = None if item["prior"] == 0 else round(variance / item["prior"] * 100, 1)
        rows.append({**item, "variance": variance, "variance_pct": pct})
    return {
        "company": COMPANY["name"],
        "period": COMPANY["period"],
        "currency": COMPANY["currency"],
        "rows": rows,
        "rows_over_threshold": [r for r in rows if abs(r["variance"]) >= 5000],
    }


@server.tool(name="demo_cap_table", title="Cap table", annotations=READ)
def demo_cap_table() -> dict:
    """The demo cap table with shares, ownership and invested capital."""
    total = sum(row["shares"] for row in CAP_TABLE)
    rows = [{**row, "ownership_pct": round(row["shares"] / total * 100, 2)} for row in CAP_TABLE]
    return {
        "company": COMPANY["name"],
        "total_shares": total,
        "rows": rows,
        "invested_total": sum(row["invested"] for row in CAP_TABLE),
    }


@server.tool(name="demo_model_diff", title="Model diff", annotations=READ)
def demo_model_diff() -> dict:
    """A sample model diff: the changed cell, before, after and why it moved."""
    return {
        "company": COMPANY["name"],
        "before": "FY26 plan v3",
        "after": "FY26 plan v4",
        "changes": MODEL_DIFF,
        "change_count": len(MODEL_DIFF),
    }


async def health(_request):
    return JSONResponse({
        "ok": True,
        "name": "yoraito-demo",
        "version": "0.1.0",
        "data": "synthetic",
        "tools": 7,
    })


async def root(_request):
    return JSONResponse({
        "name": "Yoraito Demo MCP",
        "mcp": "/mcp",
        "health": "/health",
        "data": "synthetic",
    })


# The streamable-HTTP app owns the task-group lifespan. Keep it as the top-level app and add
# the public routes to it; mounting it under another Starlette would skip that lifespan.
mcp_app = server.streamable_http_app(
    streamable_http_path="/mcp",
    stateless_http=True,
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
)
mcp_app.router.routes.insert(0, Route("/health", health))
mcp_app.router.routes.insert(0, Route("/", root))
app = mcp_app


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
