def infinte_class():
    count=1
    while True:
        yield f"Refil : {count}"
        count += 1

refill = infinte_class()
user2 = infinte_class()
for _ in range(10):
    print(next(refill))
for _ in range(10):
    print(next(user2))