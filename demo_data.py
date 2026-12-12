"""Synthetic data for the hosted Yoraito demo. No client data, no writes."""

COMPANY = {
    "name": "Aster Demo Ltd",
    "period": "2026-09",
    "currency": "USD",
    "entities": ["Aster US", "Aster UK"],
    "prepared_by": "Yoraito demo",
    "note": "Synthetic demonstration company. Every figure is invented.",
}

TRIAL_BALANCE = [
    {"account": "1000", "name": "Cash", "type": "Asset", "entity": "Aster US", "debit": 250000, "credit": 0},
    {"account": "1100", "name": "Accounts receivable", "type": "Asset", "entity": "Aster US", "debit": 180000, "credit": 0},
    {"account": "1200", "name": "Prepaid expenses", "type": "Asset", "entity": "Aster US", "debit": 20000, "credit": 0},
    {"account": "1300", "name": "Inventory", "type": "Asset", "entity": "Aster UK", "debit": 90000, "credit": 0},
    {"account": "1500", "name": "Property and equipment", "type": "Asset", "entity": "Aster US", "debit": 300000, "credit": 0},
    {"account": "2000", "name": "Accounts payable", "type": "Liability", "entity": "Aster US", "debit": 0, "credit": 120000},
    {"account": "2100", "name": "Accrued liabilities", "type": "Liability", "entity": "Aster US", "debit": 0, "credit": 60000},
    {"account": "2200", "name": "Deferred revenue", "type": "Liability", "entity": "Aster UK", "debit": 0, "credit": 40000},
    {"account": "3000", "name": "Share capital", "type": "Equity", "entity": "Aster US", "debit": 0, "credit": 300000},
    {"account": "3100", "name": "Retained earnings", "type": "Equity", "entity": "Aster US", "debit": 0, "credit": 70000},
    {"account": "4000", "name": "Revenue", "type": "Revenue", "entity": "Aster US", "debit": 0, "credit": 1250000},
    {"account": "5000", "name": "Cost of goods sold", "type": "Expense", "entity": "Aster UK", "debit": 720000, "credit": 0},
    {"account": "6000", "name": "Payroll", "type": "Expense", "entity": "Aster US", "debit": 180000, "credit": 0},
    {"account": "6100", "name": "Rent", "type": "Expense", "entity": "Aster US", "debit": 40000, "credit": 0},
    {"account": "6200", "name": "Marketing", "type": "Expense", "entity": "Aster US", "debit": 35000, "credit": 0},
    {"account": "6300", "name": "Other operating expenses", "type": "Expense", "entity": "Aster UK", "debit": 25000, "credit": 0},
]

CLOSE_TASKS = [
    {"id": "T-01", "task": "Bank reconciliation", "entity": "Aster US", "owner": "Priya", "status": "in review", "due": "2026-10-03", "exceptions": 2},
    {"id": "T-02", "task": "Accounts receivable aging", "entity": "Aster US", "owner": "Marco", "status": "prepared", "due": "2026-10-04", "exceptions": 0},
    {"id": "T-03", "task": "Accounts payable accruals", "entity": "Aster US", "owner": "Lena", "status": "blocked", "due": "2026-10-03", "exceptions": 3},
    {"id": "T-04", "task": "Inventory rollforward", "entity": "Aster UK", "owner": "Sam", "status": "not started", "due": "2026-10-05", "exceptions": 0},
    {"id": "T-05", "task": "Revenue cut-off", "entity": "Aster US", "owner": "Priya", "status": "approved", "due": "2026-10-02", "exceptions": 0},
    {"id": "T-06", "task": "Intercompany reconciliation", "entity": "Group", "owner": "Marco", "status": "in review", "due": "2026-10-06", "exceptions": 1},
    {"id": "T-07", "task": "Flux analysis", "entity": "Group", "owner": "Lena", "status": "prepared", "due": "2026-10-05", "exceptions": 0},
    {"id": "T-08", "task": "Board pack", "entity": "Group", "owner": "Sam", "status": "not started", "due": "2026-10-08", "exceptions": 0},
]

BANK = {
    "bank_balance": 260000,
    "gl_balance": 250000,
    "matched": [
        {"date": "2026-09-03", "reference": "DEP-1001", "amount": 48000, "type": "deposit"},
        {"date": "2026-09-05", "reference": "CHK-2201", "amount": -12500, "type": "payment"},
        {"date": "2026-09-09", "reference": "DEP-1002", "amount": 36000, "type": "deposit"},
        {"date": "2026-09-11", "reference": "CHK-2202", "amount": -8400, "type": "payment"},
        {"date": "2026-09-15", "reference": "DEP-1003", "amount": 52000, "type": "deposit"},
        {"date": "2026-09-17", "reference": "CHK-2203", "amount": -21000, "type": "payment"},
        {"date": "2026-09-20", "reference": "DEP-1004", "amount": 41000, "type": "deposit"},
        {"date": "2026-09-23", "reference": "CHK-2204", "amount": -15800, "type": "payment"},
        {"date": "2026-09-26", "reference": "DEP-1005", "amount": 39000, "type": "deposit"},
        {"date": "2026-09-29", "reference": "CHK-2205", "amount": -17300, "type": "payment"},
    ],
    "unmatched": [
        {"date": "2026-09-30", "reference": "DEP-1006", "amount": 12000, "type": "deposit in transit",
         "side": "GL only", "note": "Customer receipt recorded in the GL on 30 September; the bank credits it on 1 October."},
        {"date": "2026-09-30", "reference": "FEE-09", "amount": -2000, "type": "bank fee",
         "side": "Bank only", "note": "Monthly account fee; not yet recorded in the GL."},
    ],
}

FLUX = [
    {"line": "Revenue", "current": 1250000, "prior": 1180000,
     "explanation": "Higher subscription volume in Aster US, partly offset by a weaker UK renewal."},
    {"line": "Cost of goods sold", "current": 720000, "prior": 700000,
     "explanation": "Freight and hosting rose with volume; gross margin held at 42.4%."},
    {"line": "Gross profit", "current": 530000, "prior": 480000, "explanation": "Volume, net of freight."},
    {"line": "Payroll", "current": 180000, "prior": 172000,
     "explanation": "One new engineer started in August; a full month of salary landed in September."},
    {"line": "Rent", "current": 40000, "prior": 40000, "explanation": "No change; fixed lease."},
    {"line": "Marketing", "current": 35000, "prior": 38000,
     "explanation": "The autumn campaign shifted one week into October."},
    {"line": "Other operating expenses", "current": 25000, "prior": 20000,
     "explanation": "One-off legal review of the UK renewal."},
    {"line": "Operating expenses", "current": 280000, "prior": 270000, "explanation": "Payroll and legal, net of campaign timing."},
    {"line": "EBITDA", "current": 250000, "prior": 210000, "explanation": "Revenue growth outpaced the cost increase."},
]

CAP_TABLE = [
    {"holder": "Founders", "shares": 6000000, "instrument": "Common", "invested": 0},
    {"holder": "Employee option pool", "shares": 1000000, "instrument": "Options", "invested": 0},
    {"holder": "Seed investors", "shares": 3000000, "instrument": "Preferred", "invested": 3000000},
]

MODEL_DIFF = [
    {"sheet": "P&L", "cell": "D12", "item": "FY26 revenue", "before": 1250000, "after": 1310000,
     "explanation": "New UK renewal added to the forecast."},
    {"sheet": "P&L", "cell": "D18", "item": "FY26 cost of goods sold", "before": 720000, "after": 748000,
     "explanation": "Freight assumption raised from 4.0% to 4.5% of revenue."},
    {"sheet": "P&L", "cell": "D31", "item": "FY26 EBITDA", "before": 250000, "after": 282000,
     "explanation": "Net of the revenue and freight changes."},
    {"sheet": "Cash flow", "cell": "C44", "item": "FY26 capital expenditure", "before": 45000, "after": 60000,
     "explanation": "Office fit-out moved into FY26."},
]
