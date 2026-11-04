numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squares = [x**2 for x in numbers]
print(squares)

even_squares = [x**2 for x in numbers if x % 2 == 0]
print(even_squares)

dict_comp = {x: x**2 for x in range(1, 6)}
print(dict_comp)

set_comp = {x % 3 for x in numbers}
print(set_comp)

double = lambda x: x * 2
print(double(5))

add = lambda a, b: a + b
print(add(3, 4))

mapped = list(map(lambda x: x * 2, numbers[:5]))
print(mapped)

filtered = list(filter(lambda x: x % 2 == 0, numbers[:6]))
print(filtered)

from functools import reduce
sum_all = reduce(lambda a, b: a + b, numbers[:5])
print(sum_all)