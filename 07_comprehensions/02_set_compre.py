menu = [
    "masala chai",
    "Iced green tea",
    "Masala chai",
    "Iced green tea",
    "Green tea",
    "Masala chai",
    "Iced peach tea"
]

# unique_chai = {chai for chai in menu}
# print(unique_chai)

# unique_chai = {chai for chai in menu if len(chai)<10}
# print(unique_chai)



recipes ={
    "masala chai": ["ginger", "cardamom","clove"],
    "elaichi chai": ["cardamom","milk"],
    "spicy chai": ["ginger", "black pepper","clove"],
}


unique_spices = {spices for ingrediants in recipes.values() for spices in ingrediants}

print(unique_spices)