def fat(x):
    if x == 1:
        return 1
    else:
        return x * fat(x - 1)

# recursion, fat(x - 1) returns always a number and the call stack finish
# when the first number called by x multiply by the last call stack