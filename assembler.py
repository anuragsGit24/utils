n = int(input("Enter the number of assembly instructions: "))
loc = int(input("Enter the starting location: "), 16)

symtab = {}

start = loc
length = 0

for _ in range(n):
  line = input().split()

  if len(line) == 3:
    label = line[0]
    opcode = line[1]
    operand = line[2]

    if label != '-':
      symtab[label] = hex(loc)[2:].upper()

    if opcode == "WORD":
      loc += 3

    elif opcode == "RESW":
      loc += 3 * int(operand)

    elif opcode == "RESB":
      loc += int(operand)

    elif opcode == "BYTE":
      loc += len(operand) - 3

    else:
      loc += 3

length = loc - start

print("\nSymbol Table: \n")
print("Label\tAddress")

for s in symtab:
  print(s, "\t", symtab[s])

print("\nH Record")
print("H^PROG^" + hex(start)[2:].upper() + "^" + hex(length)[2:].upper())

print("\nE Record")
print("E^" + hex(start)[2:].upper())