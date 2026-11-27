def name(**kwargs):
    return(kwargs)

names = [("에어컨", 500000), ("선풍기", 100000), ("부채", 5000), ("온풍기", 200000), ("핫팩", 3000)]
print(sorted(names, key=lambda name1:name1[1], reverse=True))



def basket_total(*prices):
    return sum(prices)

name2 = ["notebook", "pen", "book"]
print(basket_total(1000, 2000))
print(sorted(name2, key=lambda name3: len(name3)))