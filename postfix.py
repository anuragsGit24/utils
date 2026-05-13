s = input("Enter infix expression: ")

stack = []
postfix = ""

p = {'+':1,'-':1,'*':2,'/':2,'^':3}

for ch in s:
    if ch.isalnum():
        postfix += ch

    elif ch == '(':
        stack.append(ch)

    elif ch == ')':
        while stack[-1] != '(':
            postfix += stack.pop()

        stack.pop()

    else:
        while stack and stack[-1] != '(' and p[ch] <= p[stack[-1]]:
            postfix += stack.pop()

        stack.append(ch)

while stack:
    postfix += stack.pop()

print("Postfix =", postfix)