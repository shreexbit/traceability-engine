import json

# ---------- Load JSON files ----------

with open("data/regulatory_clauses.json", "r") as f:
    regulations = json.load(f)

with open("data/internal_policies.json", "r") as f:
    policies = json.load(f)

with open("data/system_rules.json", "r") as f:
    system_rules = json.load(f)

# ---------- Print to verify ----------

print("REGULATORY CLAUSES:")
for r in regulations:
    print(r)

print("\nINTERNAL POLICIES:")
for p in policies:
    print(p)

print("\nSYSTEM RULES:")
for s in system_rules:
    print(s)
