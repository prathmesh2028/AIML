# Medical Expert System - Rule-based Forward Chaining
# Original Question: 6

rules = [
    {'if': ['fever', 'cough'], 'then': 'flu'},
    {'if': ['fever', 'headache'], 'then': 'dengue'},
    {'if': ['sore_throat', 'fever'], 'then': 'strep_throat'},
    {'if': ['cough', 'sore_throat'], 'then': 'cold'},
    {'if': ['flu'], 'then': 'take_rest'},
    {'if': ['dengue'], 'then': 'hospitalize'},
    {'if': ['strep_throat'], 'then': 'antibiotics'},
    {'if': ['cold'], 'then': 'drink_water'}
]

def forward_chaining(facts):
    derived = list(facts)
    changed = True

    while changed:
        changed = False
        for rule in rules:
            if all(condition in derived for condition in rule['if']):
                if rule['then'] not in derived:
                    derived.append(rule['then'])
                    changed = True

    return derived

print("=== Medical Expert System - Forward Chaining ===")
print()

print("Available Rules:")
for i, rule in enumerate(rules, 1):
    print(f"  Rule {i}: IF {' AND '.join(rule['if'])} THEN {rule['then']}")
print()

test_facts = [
    ['fever', 'cough'],
    ['fever', 'headache'],
    ['sore_throat', 'fever', 'cough']
]

for i, facts in enumerate(test_facts, 1):
    print(f"Test Case {i}:")
    print(f"  Input Facts: {', '.join(facts)}")
    conclusions = forward_chaining(facts)
    print(f"  Derived Conclusions: {', '.join(conclusions)}")
    print()

# ==========================================
# HOW TO RUN THIS PROGRAM
# ==========================================
# Python Version: Python 3.10+
# Install dependencies: None (uses only built-in Python)
#
# Run:
# python 06_medical_expert.py
# ==========================================
