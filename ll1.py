table = {
    ('E', 'i'): 'TX',
    ('X', '+'): '+TX',
    ('X', '$'): '',
    ('T', 'i'): 'i'
}

stack = ['$', 'E']

inp = input("Enter string: ") + '$'

i = 0

while len(stack) > 0:
    top = stack.pop()

    # Matching terminal
    if top == inp[i]:
        i += 1

    # Parsing table rule
    elif (top, inp[i]) in table:

        rule = table[(top, inp[i])]

        for ch in reversed(rule):
            stack.append(ch)

    else:
        print("Rejected")
        break

# Final acceptance condition
if i == len(inp):
    print("Accepted")
else:
    print("Rejected")