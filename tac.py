n = int(input('Enter the number of code statement: '))
code = []

for i in range(n):
  code.append(input())

leaders = [0]

for i in range(n):
  if "goto" in code[i]:
    x = int(code[i].split()[-1]) - 1

    if x not in leaders:
      leaders.append(x)

    if i+1 < n and i+1 not in leaders:
      leaders.append(i+1)

leaders.sort()

for i in range(len(leaders)):
  start = leaders[i]

  if i == len(leaders) - 1:
    end = n
  else:
    end = leaders[i+1]

  print()
  print(f"Block {i + 1}: ")
  for j in range(start, end):
    print(code[j])

  print()
