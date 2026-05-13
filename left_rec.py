grammar = {}

n = int(input("Enter number of productions: "))

for _ in range(n):
    p = input("Enter production: ")
    lhs, rhs = p.split("->")
    grammar[lhs] = rhs.split("|")

# ---------- FIRST ----------
def first(symbol):

    if not symbol.isupper():
        return {symbol}

    result = set()

    for prod in grammar[symbol]:
        result.add(prod[0])

    return result

# ---------- FOLLOW ----------
follow = {}

for nt in grammar:
    follow[nt] = set()

start = list(grammar.keys())[0]
follow[start].add('$')

for lhs in grammar:
    for prod in grammar[lhs]:
        for i in range(len(prod)-1):

            if prod[i].isupper():
                follow[prod[i]].add(prod[i+1])

# ---------- LEFT RECURSION ----------
print("\nLEFT RECURSION REMOVAL:\n")

for lhs in grammar:

    alpha = []
    beta = []

    for prod in grammar[lhs]:
        if prod.startswith(lhs):
            alpha.append(prod[len(lhs):])
        else:
            beta.append(prod)

    if alpha:
        print(lhs + "->", end="")
        print("|".join([b + lhs+"'" for b in beta]))

        print(lhs+"'" + "->", end="")
        print("|".join([a + lhs+"'" for a in alpha]) + "|ε")

    else:
        print(lhs + " has no left recursion")

# ---------- FIRST & FOLLOW ----------
x = input("\nEnter symbol to find FIRST and FOLLOW: ")

print("FIRST =", first(x))
print("FOLLOW =", follow[x])