s = input("Enter infix expression: ")

s = s[::-1]

s = s.replace('(', '#')
s = s.replace(')', '(')
s = s.replace('#', ')')

stack = []
prefix = ""

p = {'+':1,'-':1,'*':2,'/':2,'^':3}

for ch in s:

    if ch.isalnum():
        prefix += ch

    elif ch == '(':
        stack.append(ch)

    elif ch == ')':

        while stack[-1] != '(':
            prefix += stack.pop()

        stack.pop()

    else:

        while stack and stack[-1] != '(' and p[ch] <= p[stack[-1]]:
            prefix += stack.pop()

        stack.append(ch)

while stack:
    prefix += stack.pop()

print("Prefix =", prefix[::-1])