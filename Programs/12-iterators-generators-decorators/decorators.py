# decorators: takes another function, adds extra behavior to it, and return the enhanced function without changing its original code.
def greet(fx):
    def mfx(*args, **kwargs):
        print("Welcome!")
        fx(*args, **kwargs)
        print("Thanks for visiting!")
    return mfx

@greet
def hello():
    print("Hello, World!")

# @greet
def add(x, y):
    print(x + y)

hello()
greet(add)(10, 9)

# another way to use decorator
# greet(hello)()

# output:
# Welcome!
# Hello, World!8
# Thanks for visiting!