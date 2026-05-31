grades = (5,4,3,2,6,5,3,2)
grades1 = 5,4,3,2,6,5,3,2

print(sum(grades))
print(sum(grades1))

print(avg := sum(grades) / len(grades))

print(median := sorted(grades)[len(grades) // 2])

print(max_grade := max(grades))
print(min_grade := min(grades))

grades_set = set(grades)
print(grades_set)