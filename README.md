# Yoraito Demo MCP

A hosted, read-only MCP server over one invented company, **Aster Demo Ltd**.

It exists so people can try the shape of the Yoraito finance tools in Claude, ChatGPT and Gemini
without installing anything. Every figure is synthetic. The server has no client data, no file
access and no write tools. The real Yoraito tools run locally from https://yoraito.ai/labs.

## Tools

| Tool | What it returns |
|---|---|
| `demo_company` | Company, period, currency, entities and the synthetic-data notice |
| `demo_close_status` | Eight close tasks with owner, status, due date and exceptions |
| `demo_trial_balance` | A balanced trial balance, optionally by entity |
| `demo_bank_reconciliation` | Bank vs GL, matched items and the two reconciling items |
| `demo_flux_analysis` | Current vs prior P&L with variance and explanation |
| `demo_cap_table` | Founders, option pool and seed investors with ownership |
| `demo_model_diff` | Four model changes with before, after and reason |

All tools are annotated read-only. There is no catch-all tool and no way to change data.

## Endpoint

- MCP: `https://yoraito-demo-production.up.railway.app/mcp` (streamable HTTP, no authentication)
- Health: `https://yoraito-demo-production.up.railway.app/health`

To try it, add that MCP address as a custom connector in Claude, ChatGPT (developer mode) or Gemini.
The address is the one in `server.json`; change both together if the domain moves.

No authentication is deliberate: the data is synthetic and public. Do not put real data here.

## Local run

```bash
uv venv
uv pip install -r requirements.txt
uvicorn server:app --host 127.0.0.1 --port 8000
```

Then connect an MCP client to `http://127.0.0.1:8000/mcp`.

## Deploy

The repository has a `Dockerfile`; Railway builds it and sets `PORT`. No database or volume is
needed.

## Registry

`server.json` is the official MCP Registry record for this remote server. Publish it with the
GitHub OIDC workflow after the domain changes.

## Licence

AGPL-3.0-only. See `LICENSE`.
