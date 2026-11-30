
def unify(x, y, subs={}):
    if x == y:
        return subs

    if isinstance(x, str) and x.islower():
        subs[x] = y
        return subs

    if isinstance(y, str) and y.islower():
        subs[y] = x
        return subs

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None

        for a, b in zip(x[1:], y[1:]):
            subs = unify(a, b, subs)
            if subs is None:
                return None
        return subs

    return None


e1 = ("Knows", "x", ("Father", "x"))
e2 = ("Knows", "John", ("Father", "John"))

print("Expression 1:", e1)
print("Expression 2:", e2)

result = unify(e1, e2, {})

if result is not None:
    print("Unification Successful!")
    print("MGU:", result)
else:
    print("Unification Failed!")














Output:
Expression 1: ('Knows', 'x', ('Father', 'x'))
Expression 2: ('Knows', 'John', ('Father', 'John'))

Unification Successful!
MGU: {'x': 'John'}
