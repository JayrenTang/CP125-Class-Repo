
def get_rate_per_kg(destination):
   if destination == "Domestic":
       return 5.0
   else:
       return 15.0

def get_express_charge(is_express):
    if is_express:
        return 10.0
    else:
        return 0.0

def calculate_shipping_quote(weight, destination, is_express):
    rate_per_kg = get_rate_per_kg(destination)
    express_surcharge = get_express_charge(is_express)
    return (weight * rate_per_kg) + express_surcharge

print(calculate_shipping_quote(2, "Domestic", True))