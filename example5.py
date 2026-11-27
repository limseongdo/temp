stock = 5
orders = [2, 0, 4, 1]
for order in orders:
    if order == 0:
        continue
    if order > stock:
        print("재고 부족:", order)
        break
    stock -= order
    print("출고", order, "남은 재고", stock)

count = 0
while count < 3:
    count += 1
print("반복 횟수", count)