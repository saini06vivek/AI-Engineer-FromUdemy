tea_prices_inr={
    "masla chai ": 40,
    "green tea ": 50,
    "lemon tea ": 200,
}


price_to_usd ={tea:price / 80 for tea, price in tea_prices_inr.items()}
print(price_to_usd)