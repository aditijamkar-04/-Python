
# Method Overloading and Polymorphism


# 1. Method Overloading Example

class Method_Overloading:

    def addition(self, a, b, c=None):
        if c is None:
            return a + b

        return a + b + c


obj = Method_Overloading()

print(obj.addition(2, 3))
print(obj.addition(2, 3, 0))


# 2. Variable-Length Arguments Using *args

class Addition:

    def do_Addition(self, *args):
        return sum(args)


obj = Addition()

print(obj.do_Addition(2, 3))
print(obj.do_Addition(2, 3, 4, 5, 6))


# 3. Operator Overloading / Polymorphic Operators

# Addition of integers
print(3 + 4)

# Concatenation of strings
print("abc" + "pqr")

# Concatenation of lists
print([2, 3, 4] + [6, 7, 8])
