def sum_values(*args): #* = 튜플 = ()
    return sum(args)

def profile(**kwargs): #** = 딕셔너리 = {}
    return kwargs

print(sum_values(3, 5, 7))
print(profile(name="민수", level="basic"))
items = [("pen", 1500), ("book", 12000)]    #[] = list
print(sorted(items, key=lambda item: item[1], reverse=True))