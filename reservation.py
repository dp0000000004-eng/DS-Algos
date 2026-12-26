def billing(data: list):
    pointer = 0
    total_price = 0
        
    for items in data:
        for title in items:
            total_price += data[pointer][title]
            pointer += 1

    print(total_price)

def main():
    data = {'orders': [{'title': 'panner', 'quantty': 2, 'price_each': 242.0}, {'title': 'biriyani', 'quantty': 2, 'price_each': 102.67}]}
    bill = []
    for order in data['orders']:
        total_per_menu = order['quantty'] * order['price_each']
        bill.append({order['title']:total_per_menu})

            
    billing(bill)

print(main())