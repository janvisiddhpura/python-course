# generators: it'll not store all the values but it'll generate the values on the fly and yield them one by one. It uses yield keyword instead of return keyword.
# 'yield' return a value from a generator function and pauses the function saving all its states and later continues from there on successive calls.
def my_generator():
    for i in range(10):
        yield i

obj = my_generator()
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))

"""
another way to print all the values from generator function
my_generator() / object of generator function
"""
# for i in my_generator():
#     print(i)

# output:
# 0
# 1
# 2
# 3