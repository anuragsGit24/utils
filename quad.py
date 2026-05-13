exp = input("Enter postfix expression: ")

stack = []
temp = 1

print("Op\tArg1\tArg2\tResult")

for ch in exp:

    if ch.isalnum():
        stack.append(ch)

    else:
        a = stack.pop()
        b = stack.pop()

        res = "t" + str(temp)
        temp += 1

        print(ch,"\t",b,"\t",a,"\t",res)

        stack.append(res)