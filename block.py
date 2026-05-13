n = int(input("Enter number of assembly instructions: "))
start = int(input("Enter starting location: "), 16)

blocks = {}
current = "DEF"

for _ in range(n):
  line = input().split()

  if line[0] == "USE":
    current = line[1]

    if current not in blocks:
      blocks[current] = 0

  else:
    if current not in blocks:
      blocks[current] = 0


    if "RESW" in line:
      blocks[current] += int(line[-1]) * 3

    elif line[0] not in ["START", "END"]:
      blocks[current] += 3

print("\nBlocks Table: \n")
print("Block\tName\tStarting Address\tLength")

addr = start
i = 0

for b in blocks:
  print(i, "\t", b, "\t", hex(addr)[2:].upper(), "\t", hex(blocks[b])[2:].upper())
  addr += blocks[b]
  i += 1