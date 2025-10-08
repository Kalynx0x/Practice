
courses = ['Python', 'Java', 'C#', 'C++', 'C', 'JavaScript']
courses2 = ['Math', 'Sport']
courses.append('PHP')
courses.insert(0, 'html')

print(courses)

courses.extend(courses2)
print(courses)

courses.remove('PHP')
print(courses)

courses.sort()
print(courses)

courses.sort(reverse=True)
print(courses)

sorted_courses = sorted(courses)
print(sorted_courses)

print(courses.index('Python'))
print('money' in courses)

for item in courses:
    print(item)

for index, item in enumerate(courses, start=1):
    print(index, item)

courses_str = ', '.join(courses)
print(courses_str)

new_list = courses_str.split(',')
print(new_list)