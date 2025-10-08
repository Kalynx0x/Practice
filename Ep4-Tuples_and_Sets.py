
#mutable
list_1 = ['History', 'Math', 'Physics', 'Chemistry']
list_2 = list_1

print(list_1)
print(list_2)

# list_1[0] = 'Art'

# print(list_1)
# print(list_2)

# immutable instead of [] its ()
#tuple_1 = ('History', 'Math', 'Physics', 'Chemistry')
#tuple_2 = tuple_1

# print(tuple_1)
# print(tuple_2)


#Sets
cs_courses = {'C', 'C++', 'C#', 'Java'}
print(cs_courses)
cs_courses = {'C', 'C++', 'C#', 'Java'}
art_courses = {'C', 'C++', 'history', 'art'}
print(cs_courses.intersection(art_courses))
print(cs_courses.difference(art_courses))
print(cs_courses.union(art_courses))


# Empty List
empty_list = []
empty_list = list()

# Empty Tuples
empty_tuple = ()
empty_tuple = tuple()

# Empty Set
empty_set = {} # this isnt right - this is a dict
empty_set = set()

