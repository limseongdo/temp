raw = " book,pen,bag "
items = raw.strip().split(",")
print(items)
print(" / ".join(items).upper())
price = int("12000")
print(f"단가 {price:,}원, 상품 {len(items)}개")
print("pen" in items, raw.count("b"))