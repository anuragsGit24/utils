exp = input("Enter postfix expression: ")

stack = []
temp = 0

print("Index\tOp\tArg1\tArg2")

for ch in exp:

    if ch.isalnum():
        stack.append(ch)

    else:
        a = stack.pop()
        b = stack.pop()

        print(temp,"\t",ch,"\t",b,"\t",a)
        stack.append("(" + str(temp) + ")")
        temp += 1