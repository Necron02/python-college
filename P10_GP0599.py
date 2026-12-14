 
# Knowledge Base using Forward Chaining and Resolution

# Facts
facts = {"C", "H"}

# Rules: (conditions, conclusion)
rules = [
    (["C"], "R"),
    (["R"], "W"),
    (["H", "C"], "R")
]

# Display Knowledge Base
print("KNOWLEDGE BASE")
print("Facts:", facts)
print("Rules:")
print("C -> R")
print("R -> W")
print("H AND C -> R")

query = "W"


# ---------------- FORWARD CHAINING ----------------

def forward_chaining():
    known = facts.copy()
    print("\nFORWARD CHAINING")
    print("Initial facts:", known)

    while True:
        new_fact = False

        for conditions, result in rules:
            if all(c in known for c in conditions) and result not in known:
                known.add(result)
                print(conditions, "->", result, "derived")
                new_fact = True

        if not new_fact:
            break

    print("Final facts:", known)
    return query in known


# ---------------- RESOLUTION ----------------

def resolution():
    print("\nRESOLUTION")

    # Convert KB into clauses
    clauses = [
        {"C"},
        {"H"},
        {"~C", "R"},
        {"~R", "W"},
        {"~H", "~C", "R"}
    ]

    # Negate the query
    clauses.append({"~W"})

    print("Initial clauses:")
    for c in clauses:
        print(c)

    step = 1

    while True:
        new_clauses = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                c1 = clauses[i]
                c2 = clauses[j]

                for literal in c1:
                    opposite = literal[1:] if literal.startswith("~") else "~" + literal

                    if opposite in c2:
                        result = (c1 - {literal}) | (c2 - {opposite})

                        # Remove tautological clauses
                        if any(
                            (x.startswith("~") and x[1:] in result)
                            or ("~" + x) in result
                            for x in result if not x.startswith("~")
                        ):
                            continue

                        if not result:
                            print("Step", step, ":", c1, "and", c2, "->", result)
                            print("Empty clause found!")
                            return True

                        if result not in clauses and result not in new_clauses:
                            new_clauses.append(result)
                            print("Step", step, ":", c1, "and", c2, "->", result)
                            step += 1

        if not new_clauses:
            return False

        clauses.extend(new_clauses)


# ---------------- FINAL RESULTS ----------------

fc_result = forward_chaining()
res_result = resolution()

print("\nFINAL RESULTS")
print("Forward Chaining:", fc_result)
print("Resolution:", res_result)
