# chai = "Ginger chai"

# def preparing_chai(order):
#     print("preparing ",chai)

# preparing_chai(chai)

# print(chai)

# chai =[1,2,3]

# def edit_chai(cup):
#     chai[1]=42
#     print("edited_chai",chai)

# edit_chai(chai)

# print(chai)


# def make_chai(tea,milk,sugar):
#     print(tea,milk,sugar)

# make_chai("darjeeling","yes","low")
# make_chai(tea="green", milk="no",sugar="high")


# def special_chai(*ingrediants, **extras): #  * - args (arguments) || ** - kwargs (key word arguments)
#     print("Ingrediants", ingrediants)
#     print("Extras",extras)


# special_chai("cardmom","Ginger", sweetner = "honey", foam ="yes")

# def chai_order(order =[]):
#     order.append("masala")
#     print(order)

# chai_order()
# chai_order()



def chai_order(order =None):
    if order is None:
        order=[]
    print(order)

chai_order()
chai_order()