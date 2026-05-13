action = {
    (0,'c'):('s',3),
    (0,'d'):('s',4),

    (1,'$'):('acc',),

    (2,'c'):('s',3),
    (2,'d'):('s',4),

    (3,'c'):('s',3),
    (3,'d'):('s',4),

    (4,'c'):('r',3),
    (4,'d'):('r',3),
    (4,'$'):('r',3),

    (5,'$'):('r',1),

    (6,'c'):('r',2),
    (6,'d'):('r',2),
    (6,'$'):('r',2)
}

goto = {
    (0,'S'):1,
    (0,'C'):2,
    (2,'C'):5,
    (3,'C'):6
}

prod = {
    1:('S',2),
    2:('C',2),
    3:('C',1)
}

stack = [0]

inp = input("Enter string: ") + '$'

i = 0

while True:

    state = stack[-1]
    symbol = inp[i]

    if (state,symbol) not in action:
        print("Rejected")
        break

    act = action[(state,symbol)]

    if act[0] == 's':

        stack.append(symbol)
        stack.append(act[1])

        i += 1

    elif act[0] == 'r':

        lhs,rhs = prod[act[1]]

        stack = stack[:-2*rhs]

        state = stack[-1]

        stack.append(lhs)
        stack.append(goto[(state,lhs)])

    elif act[0] == 'acc':

        print("Accepted")
        break