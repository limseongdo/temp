total = 0
for number in range(1, 11):
    if number % 2 != 0:
        continue
    total += number
print(total)

print("---------------------")

a = 0
for number1 in range(1, 21):
    if number1 % 2 == 0:
        continue
    a += number1
print(a)

print("---------------------")

b = 0
while b < 50:
    if b % 2 == 0:
        print(b)
    b += 1

print("---------------------")

c = 0
while c < 35:
    if c % 2 != 0:
        print(c)
    c += 1
