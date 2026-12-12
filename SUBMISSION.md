# Directory submission copy

Use this for the Claude Connectors Directory, the ChatGPT plugin directory and the Gemini
Connected Apps console. The server is public, read-only and needs no authentication.

## Listing

- **Name:** Yoraito Demo
- **Tagline:** A read-only synthetic finance workspace: close status, trial balance, bank reconciliation, flux, cap table and model diff.
- **Description:** Yoraito Demo is a read-only MCP server over one invented company, Aster Demo Ltd. It shows the shape of the Yoraito finance tools without installing anything: eight close tasks with owners and exceptions, a balanced trial balance, a bank reconciliation with two reconciling items, a P&L flux with explanations, a cap table and a model diff. Every figure is synthetic. There is no client data, no file access and no write tool. The real Yoraito tools run locally from https://yoraito.ai/labs.
- **Categories:** Finance, Productivity, Data and analytics.
- **Documentation:** https://yoraito.ai/mcp
- **Privacy policy:** https://yoraito.ai/privacy-policy
- **Support:** https://yoraito.ai/contact
- **Icon:** `icon-512.png` in this repository.
- **MCP URL:** https://yoraito-demo-production.up.railway.app/mcp
- **Authentication:** none.
- **Data access:** reads synthetic data only; does not write.
- **Test account:** none needed.

## Use cases

1. Review a month-end close: tasks, owners, status and exceptions.
2. Check a trial balance and confirm debits equal credits.
3. Explain a bank reconciliation difference and the items behind it.
4. Explain P&L flux against the prior period.
5. Inspect a cap table and a model diff.

## Test cases

| Prompt | Expected tool |
|---|---|
| What is the demo company and period? | `demo_company` |
| Show the close status and the exceptions. | `demo_close_status` |
| Is the trial balance balanced? | `demo_trial_balance` |
| Why does the bank balance differ from the GL? | `demo_bank_reconciliation` |
| What explains the EBITDA movement? | `demo_flux_analysis` |
| Who owns the company? | `demo_cap_table` |
| What changed between the two model versions? | `demo_model_diff` |

## Boundaries to state in review

- Synthetic data only; not a production finance system.
- Read-only; no approvals, payments, postings or writes.
- The real local tools are separate downloads at https://yoraito.ai/labs.
- No authentication because there is no user data.
