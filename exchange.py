amount_idr = float(input("Enter amount in IDR: "))
rate = float(input("Enter exchange rate (1 IDR = ? KRW): "))

# Convert the entered amount from IDR to KRW.
amount_krw = amount_idr * rate

print(f"{amount_idr:,.2f} IDR = {amount_krw:,.2f} KRW")
