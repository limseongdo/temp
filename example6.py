def discount(price, rate=0.1):
    if not 0 <= rate < 1:
        raise ValueError("할인율은 0 이상 1 미만입니다.")
    return round(price * (1 - rate))

def receipt(name, price, rate=0.1):
    final = discount(price, rate)
    return f"{name}: {price:,}원 -> {final:,}원"

print(receipt("노트", 12000))
print(receipt("가방", 30000, rate=0.2))
print(discount(5000, 0))