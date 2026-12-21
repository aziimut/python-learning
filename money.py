def total(amounts):
    result = 0  
    for amount in amounts:
        result += amount 
    return result 

def biggest_category(data):
    biggest_total = 0 
    best_name = ""
    for category, amounts in data.items():
        category_total = total(amounts)
        if category_total > biggest_total:
            biggest_total = category_total
            best_name = category
    return best_name, biggest_total

def format_money(amount):
    return f"{amount:.2f} грн"