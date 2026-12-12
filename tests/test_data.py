from demo_data import BANK, CAP_TABLE, TRIAL_BALANCE


def test_trial_balance_is_balanced():
    assert sum(row["debit"] for row in TRIAL_BALANCE) == sum(row["credit"] for row in TRIAL_BALANCE)


def test_bank_reconciliation_explains_the_difference():
    difference = BANK["bank_balance"] - BANK["gl_balance"]
    assert difference == sum(item["amount"] for item in BANK["unmatched"])


def test_cap_table_totals_ten_million_shares():
    assert sum(row["shares"] for row in CAP_TABLE) == 10_000_000
