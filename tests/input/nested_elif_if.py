def test(op, a, b):
    if op == 'x':
        pass
    elif op == 'y':
        if a > b:
            a = 0
            b = 1
    elif op == 'z':
        pass
    return a
