grammar = {}

n = int(input("Enter number of productions: "))

for _ in range(n):
    p = input("Enter production: ")
    lhs, rhs = p.split("->")
    grammar[lhs] = rhs.split("|")

def first(symbol):
    result = set()

    if not symbol.isupper():
        result.add(symbol)
        return result

    for prod in grammar[symbol]:
        result |= first(prod[0])

    return result

x = input("Enter symbol: ")
print("FIRST =", first(x))