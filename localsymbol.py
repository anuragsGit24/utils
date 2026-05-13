n = int(input("Enter number of assembly instructions: "))
loc = 0

symbtab = {}
extdef= []
extref =[]

for _ in range(n):

  line = input().split()

  if "START" in line:
    loc = int(line[-1])

  elif line[0] == "EXTDEF":
    extdef = line[1].split(",")

  elif line[0] == "EXTREF":
    extref = line[1].split(",")

  elif line[0] == "END":
    break

  else:
    if len(line) == 3:
      label = line[0]
      symbtab[label] = loc

    loc += 3

print("D record")
print("D^" , end="")

for s in extdef:
  print(s + "^" + format(symbtab[s], '06X'), end="")

print()

print("\nR record")
print("R^" , "^".join(extref))

print("\nSymbol Table : \n")
print("Symbol\tAddress")

for s in symbtab:
  print(s, "\t", format(symbtab[s], '06X'))
