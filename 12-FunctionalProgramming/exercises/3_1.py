# transactions in EUR
transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]

# converts EUR to PLN using lambda and map
transactions_in_pln = list(map(lambda x: x * 4.5, transactions_in_eur))

# print PLN list
for amount in transactions_in_pln:
    print(f"{amount:.2f}")