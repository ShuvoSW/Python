import functools
square = lambda x: x*x
print(square(4))
square = lambda a,b: a+b
print(square(1,2))

students = [('shuvo',60),('joy',49),('likhon',100)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)

#map
nums = [1,2,3,4]
sq_nums = list(map(lambda x: x*x,nums))
print(sq_nums)

#filter
even = list(filter(lambda x: x%2==0,nums))
print(even)

#reduce
add = functools.reduce(lambda x,y: x+y,nums)
print(add)