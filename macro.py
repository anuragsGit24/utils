n = int(input("Enter number of assembly instructions: "))
code = []

for _ in range(n):
  code.append(input())

deftab = []
nametab = []

for i in range(len(code)):
  line = code[i]

  if line == "MACRO":
    inside = True
    start = len(deftab)

  elif inside:
    deftab.append(line)

    if "MEND" in line:
      end = len(deftab) - 1
      name = deftab[start].split()[0]
      nametab.append((name, start, end))
      inside = False


print("\nDEFINITION TABLE : \n")
print("ID\tLABEL")

for i in range(len(deftab)):
  print(i, "\t", deftab[i])


print("\nNAME TABLE : \n")
print("Name\tStart\tEnd")
for x in nametab:
  print(x[0], "\t", x[1], "\t", x[2])

