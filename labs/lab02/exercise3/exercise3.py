
def get_rate_per_kg(destination):
    if destination == 'Domestic':
        rate = 5
    elif destination == 'International':
        rate = 15
    return rate

def get_express_charge(is_express):
    if is_express == True:
        return 10.0
    else :
        return 0

def calculate_shipping_quote(weight, destination, is_express):
    final_quotes  = (weight * get_rate_per_kg(destination)) + get_express_charge(is_express)
    return final_quotes
