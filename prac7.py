facts = ["hungry"]

def rule1(facts):
    if "hungry" in facts:
        print("Rule Applied: You are hungry → Eat food")
        facts.remove("hungry")
        facts.append("eating")

def rule2(facts):
    if "eating" in facts:
        print("Rule Applied: Eating → Not hungry anymore")
        facts.remove("eating")
        facts.append("full")

rules = [rule1, rule2]

def run_production_system(facts, rules):
    print("Initial Facts:", facts)
    
    for rule in rules:
        rule(facts)
    
    print("Final Facts:", facts)

run_production_system(facts, rules)