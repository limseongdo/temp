def average(*scores):
    if not scores:
        return 0
    return sum(scores) / len(scores)

def order(**options):
    return options

print(average(80, 90, 100))
print(average())
print(order(size="L", color="blue"))
students = [("민수", 85), ("지영", 92), ("현우", 78)]
print(max(students, key=lambda student: student[1]))