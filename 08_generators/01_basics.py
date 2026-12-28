def service_chai():
    yield "cup 1 : Masala chai"
    yield "cup 2 : Elaichi chai"
    yield "cup 3 : Ginger chai"


# stall = service_chai()

# for cups in stall:
#     print(cups)


chai = service_chai()
print(next(chai))
print(next(chai))
print(next(chai))
# print(next(chai))  # gives error