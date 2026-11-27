score = 90
if score < 0 or score > 100:
    grade = "오류"
elif score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else :
    grade = "C"
print(grade)