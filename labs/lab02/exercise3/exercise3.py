
def get_rate_per_kg(destination):
   if destination == "Domestic": 
       return 5.00
   else:
       return 15.00  

def get_express_charge(is_express):
    if is_express == "True":
        return 10.00
    else:
        return 0

def calculate_shipping_quote(weight, destination, is_express):
    """
    Calculates final quote: (weight * rate) + express_charge
    """
rate =get_rate_per_kg(destination)
express_charge = get_express_charge(is_express)
total = (weight * rate) + express_charge
return total
   