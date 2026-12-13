
# Decorators


# 1. Basic Decorator

def decorator_function(func):

    def wrapper():
        print("function with existing functionality")
        print("adding some some extra function")

    return wrapper


@decorator_function
def original_function():
    print("function with existing functionality")


original_function()


# 2. Decorator with Arguments

def decorator_addition(func):

    def wrapper(a, b):
        print(func(a, b))
        print([2, 3, 4, 5, 6] + [10, 11, 12])

    return wrapper


@decorator_addition
def add(a, b):
    return a + b


add(5, 6)


# 3. Premium Access Decorator

def premium_required(func):

    def wrapper(user):
        if user["plan"] == "premium":
            return func(user)

        else:
            print("upgrade your netflix")

    return wrapper


@premium_required
def netflix_user(user):
    print("enjoy a netflix")


user1 = {"name": "abc", "plan": "free"}
user2 = {"name": "pqr", "plan": "premium"}

netflix_user(user1)
netflix_user(user2)
