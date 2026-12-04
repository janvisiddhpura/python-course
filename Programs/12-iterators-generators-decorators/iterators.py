# iteration: general term for looping over a sequence of elements.
# iterator: an object that allows to traverse thriugh a sequence of data without having to store the entire sequence in memory. It implements two methods: __iter__() and __next__().
# iterable: an object that can be iterated over, meaning it can return an iterator. It generates an iterator when passed to iter() method.
# can check with dir(): if it doesn't have __next__() method, then it's not an iterator. But if it has __iter__() method, then it's an iterable.
 
# 1. building a for loop:
def my_for_loop(iterable):
    iterator = iter(iterable)
    while True:
        try:
            print(next(iterator))
        except StopIteration:
            break

a = range(1, 7)
my_for_loop(a)

b = [11, 22, 33, 44, 55]
my_for_loop(b)