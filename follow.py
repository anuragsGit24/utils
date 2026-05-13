grammar = {}

n = int(input("Enter number of productions: "))

for _ in range(n):
    p = input("Enter production: ")
    lhs, rhs = p.split("->")
    grammar[lhs] = rhs.split("|")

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


# for lhs in grammar: 
#     alpha = []
#     beta = []
    
#     for prod in grammar[lhs]:
#         if prod.startswith(lhs):
#             alpha.append(prod[len(lhs):])
#         else :
#             beta.append(prod)

#     if alpha:
#       print(lhs + "->", end="")
#       print("|".join([b + lhs+"'" for b in beta]))

#       print(lhs+"'" +"->", end="")
#       print("|".join([a + lhs+"'" for a in alpha]) + "|e")

#     else:
#       print(lhs + 'no recurison found')

x = input("Enter symbol: ")
print("FOLLOW =", follow[x])