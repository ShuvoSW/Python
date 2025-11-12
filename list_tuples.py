a = [1,2,3, 'shuvo', 'joy', 8.9, 3.4]
# a [0] = 100
# # list mutable
# print(a[0])
# print(a[-1])
# print(len(a))

# s = "Hello"
# print(list(s))
a.append([3,6,6])
print(a.index(3))
a.reverse()
print(a)

# Tuple
t = (1,3,4)
# t[0] = 12 # immutable and in changeable
t_r = tuple(reversed(t))
print(t_r)
