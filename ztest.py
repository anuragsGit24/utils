# FIRST /FOLLOW/LL(1) Parsing Table
# grammar = {}

# n = int(input("Enter number of productions: "))

# for _ in range(n):
#   p = input('Enter rules: ')
#   lhs, rhs = p.split("->")
#   grammar[lhs] = rhs.split("|")

# for lhs in grammar:
#   alpha = []
#   beta = []

#   for prod in grammar[lhs]:
#     if prod.startswith(lhs):
#       alpha.append(prod[len(lhs):])
#     else:
#       beta.append(prod)

#   if alpha: 
#     print(lhs + "->", end="")
#     print("|".join(b + lhs+"'" for b in beta))

#     print(lhs+"'" + "->", end="")
#     print("|".join(a + lhs+"'" for a in alpha) + "|e")
#   else:
#     print(lhs + "no recursion found")  

# def first(symbol):
#   res = set()

#   if not symbol.isupper():
#     res.add(symbol)
#     return res
  
#   for prod in grammar[symbol]:
#     res |= first(prod[0])

#   return res

# follow = {}

# for nt in grammar:
#   follow[nt] = set()

# start = list(grammar.keys())[0]
# follow[start].add('$')

# for lhs in grammar:
#   for prod in grammar[lhs]:
#     for i in range(len(prod) - 1):
#       if prod[i].isupper():
#         follow[prod[i]].add(prod[i+1])


# for lhs in grammar:
#   alpha = []
#   beta = []

#   for prod in grammar[lhs]:
#     if prod.startswith(lhs):
#       alpha.append(prod[len(lhs):])
#     else:
#       beta.append(prod)

#   if alpha: 
#     print(lhs + "->", end="")
#     print("|".join(b + lhs+"'" for b in beta))

#     print(lhs+"'" + "->", end="")
#     print("|".join(a + lhs+"'" for a in alpha) + "|e")
#   else:
#     print(lhs + "no recursion found")

# x = input("Enter symbol: ")
# print("FIRST =", first(x))
# print("FOLLOW =", follow[x])

# LL(1) Parsing Table
# table = {
#     ('E', 'i'): 'TX',
#     ('X', '+'): '+TX',
#     ('X', '$'): '',
#     ('T', 'i'): 'i'
# }

# inp = input("Enter string: ") + '$'
# stack = ['$', 'E']
# i = 0

# while len(stack) > 0:

#   top = stack.pop()

#   if top == inp[i]:
#     i+=1

#   elif (top, inp[i]) in table:
#     rule = table[(top, inp[i])]

#     for ch in reversed(rule):
#       stack.append(ch)

#   else:
#       print("Rejected")
#       break


# if i == len(inp):
#   print("Accepted")
# else:
#   print("Rejected")


# Postfix Conversion - Infix to Postfix and Quadruples / Triples Generation
# inp = input("Enter infix expression: ")

# postfix = ""
# stack = []

# p = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}

# for ch in inp:

#   if ch.isalnum():
#     postfix += ch

#   elif ch =='(':
#     stack.append(ch)

#   elif ch == ')':
#     while stack[-1] != '(':
#       postfix += stack.pop()

#     stack.pop()

#   else:
#     while stack and stack[-1] != '(' and p[ch] <= p[stack[-1]]:
#       postfix += stack.pop()

#     stack.append(ch)


# while stack:
#   postfix += stack.pop()

# print("Postfix =", postfix)

# s1 = []
# temp = 1

# print("Quadruples:" )
# print("Op\tArg1\tArg2\tResult")

# for ch in postfix:
#   if ch.isalnum():
#     s1.append(ch)

#   else:
#     a = s1.pop()
#     b = s1.pop()

#     res = "t" + str(temp)
#     temp +=1

#     print(ch,"\t",b,"\t",a,"\t",res)
#     s1.append(res)


# s2 = []
# t2 = 0

# print("Triples:")
# print("Index\tOp\tArg1\tArg2")

# for ch in postfix:
#   if ch.isalnum():
#     s2.append(ch)

#   else:
#     a = s2.pop()
#     b = s2.pop()

#     print(t2, "\t", ch, "\t", b, "\t", a)
#     res = "(" + str(t2) + ")"
#     s2.append(res)
#     t2 += 1
    
  

# THREE ADDRESS CODE GENERATION
n = int(input("Enter the number of code statements: "))

code = []

for _ in range(n):
  code.append(input())

leaders = [0]

for i in range(n):
  if "goto" in code[i]:
    x = int(code[i].split()[-1]) - 1

    if x not in leaders:
      leaders.append(x)

    if i +1 < n and i + 1 not in leaders:
      leaders.append(i + 1)

leaders.sort()

for i in range(len(leaders)): 
  start = leaders[i]


  if i == len(leaders) - 1:
    end = n
  else:
    end = leaders[i + 1]

  print()
  print("Block", i + 1)
  for j in range(start, end):
    print(code[j])

  print()
