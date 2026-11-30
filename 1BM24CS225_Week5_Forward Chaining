
# Facts in Knowledge Base
facts = [
    ("Owns", "A", "T1"),
    ("Missile", "T1"),
    ("American", "Robert"),
    ("Enemy", "A", "America")
]

# Rules
rules = [
    ("Missile", "Weapon"),
    ("Enemy", "Hostile"),
]

# Query
query = ("Criminal", "Robert")


def forward_chaining(facts):
    while True:
        new_facts = []

        # Rule 1: Missile(x) -> Weapon(x)
        for fact in facts:
            if fact[0] == "Missile":
                new = ("Weapon", fact[1])
                if new not in facts:
                    new_facts.append(new)

        # Rule 2: Enemy(x, America) -> Hostile(x)
        for fact in facts:
            if fact[0] == "Enemy" and fact[2] == "America":
                new = ("Hostile", fact[1])
                if new not in facts and new not in new_facts:
                    new_facts.append(new)

        # Rule 3: Missile(x) and Owns(A,x)
        #         -> Sells(Robert,x,A)
        for m in facts:
            for o in facts:
                if (m[0] == "Missile" and
                    o[0] == "Owns" and
                    m[1] == o[2] and o[1] == "A"):

                    new = ("Sells", "Robert", m[1], "A")
                    if new not in facts and new not in new_facts:
                        new_facts.append(new)

        # Rule 4: Crime rule
        for a in facts:
            for w in facts:
                for s in facts:
                    for h in facts:
                        if (a[0] == "American" and
                            w[0] == "Weapon" and
                            s[0] == "Sells" and
                            h[0] == "Hostile" and
                            a[1] == s[1] and
                            w[1] == s[2] and
                            s[3] == h[1]):

                            new = ("Criminal", a[1])
                            if new not in facts and new not in new_facts:
                                new_facts.append(new)

        if not new_facts:
            break

        for fact in new_facts:
            facts.append(fact)
            print("Derived:", fact)

    return facts


print("Initial Knowledge Base:")
for fact in facts:
    print(fact)

facts = forward_chaining(facts)

print("\nFinal Knowledge Base:")
for fact in facts:
    print(fact)

print("\nQuery:", query)

if query in facts:
    print("Robert is a Criminal - SUCCESS!")
else:
    print("Query Failed!")








Sample Output :


Initial Knowledge Base:
('Owns', 'A', 'T1')
('Missile', 'T1')
('American', 'Robert')
('Enemy', 'A', 'America')

Derived: ('Weapon', 'T1')
Derived: ('Hostile', 'A')
Derived: ('Sells', 'Robert', 'T1', 'A')
Derived: ('Criminal', 'Robert')

Final Knowledge Base:
('Owns', 'A', 'T1')
('Missile', 'T1')
('American', 'Robert')
('Enemy', 'A', 'America')
('Weapon', 'T1')
('Hostile', 'A')
('Sells', 'Robert', 'T1', 'A')
('Criminal', 'Robert')

Query: ('Criminal', 'Robert')

Robert is a Criminal - SUCCESS!
