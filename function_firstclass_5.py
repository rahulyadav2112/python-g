def pay_by_upi(amount):
    print("paid rs",amount,"using upi")
pay_by_upi(300)

def pay_by_card(amount):
    print("paid rs",amount,"using card")
pay_by_card(1000)

payments = {"upi":pay_by_upi,"card" : pay_by_card}
print(payments)

payments ["upi"](500) 
payments ["card"](1200)  