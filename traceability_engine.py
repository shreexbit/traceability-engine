def llm_explain_mismatch(issue_type, allowed, actual):
    """
    Simulated LLM explanation.
    In production, this would call an LLM API.
    """

    if issue_type == "POLICY":
        return (
            f"The internal policy permits a Loan-to-Value ratio of {actual}%, "
            f"which exceeds the regulatory limit of {allowed}%. "
            "This creates a compliance gap and exposes the bank to potential "
            "regulatory penalties and increased credit risk."
        )

    if issue_type == "SYSTEM":
        return (
            f"The underwriting system allows loans up to {actual}% LTV, "
            f"which breaches the regulatory cap of {allowed}%. "
            "This indicates a system-level control failure that could result "
            "in non-compliant loan approvals."
        )
        
def print_trace(reg_clause, policy=None, system=None, status="UNKNOWN"):
    print("\n🔗 END-TO-END TRACE")
    print(f"Regulation  : {reg_clause}")

    if policy:
        print(f"Policy      : {policy}")
    else:
        print("Policy      : N/A")

    if system:
        print(f"System Rule : {system}")
    else:
        print("System Rule : N/A")

    print(f"FINAL STATUS: {status}")

import json

# -------- Load data --------

with open("data/regulatory_clauses.json", "r") as f:
    regulations = json.load(f)

with open("data/internal_policies.json", "r") as f:
    policies = json.load(f)

with open("data/system_rules.json", "r") as f:
    system_rules = json.load(f)

# -------- Extract regulatory LTV limit --------
# Assume regulator is source of truth

regulatory_ltv = regulations[0]["limit_percent"]
regulatory_clause_id = regulations[0]["clause_id"]


print("\nREGULATORY LTV LIMIT:", regulatory_ltv, "%")
print("-" * 50)

# -------- Check policy alignment --------

print("\nCHECKING INTERNAL POLICIES:")
for policy in policies:
    if policy["limit_percent"] > regulatory_ltv:
        print(
            f"\n❌ POLICY MISMATCH: {policy['policy_id']} allows "
            f"{policy['limit_percent']}% but regulation allows only {regulatory_ltv}%"
        )

        explanation = llm_explain_mismatch(
            issue_type="POLICY",
            allowed=regulatory_ltv,
            actual=policy["limit_percent"]
        )

        print("🧠 LLM EXPLANATION:")
        print(explanation)

        print_trace(
            reg_clause=regulatory_clause_id,
            policy=policy["policy_id"],
            system=None,
            status="NON-COMPLIANT"
        )

    else:
        print(
            f"✅ POLICY OK: {policy['policy_id']} complies with regulation"
        )


# -------- Check system alignment --------

print("\nCHECKING SYSTEM RULES:")
for rule in system_rules:
    system_ltv_percent = rule["value"] * 100

    if system_ltv_percent > regulatory_ltv:
        print(
            f"\n🚨 SYSTEM RISK: {rule['system_rule_id']} allows "
            f"{system_ltv_percent}% but regulation allows only {regulatory_ltv}%"
        )

        explanation = llm_explain_mismatch(
            issue_type="SYSTEM",
            allowed=regulatory_ltv,
            actual=system_ltv_percent
        )

        print("🧠 LLM EXPLANATION:")
        print(explanation)

        print_trace(
            reg_clause=regulatory_clause_id,
            policy="BANK_POLICY_001",
            system=rule["system_rule_id"],
            status="NON-COMPLIANT"
        )

    else:
        print(
            f"✅ SYSTEM OK: {rule['system_rule_id']} complies with regulation"
        )

