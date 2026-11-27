age = 15
has_ticket = True
if age < 0:
    message = "나이 오류"
elif age >= 19 and has_ticket:
    message = "입장 가능"
elif has_ticket:
    message = "보호자 동반 입장"
else:
    message = "입장권 필요"

print(message)
print(not has_ticket, age >= 13 or has_ticket)