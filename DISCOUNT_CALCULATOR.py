def discount(x):
    if x < 1000:
        x = x-x*0.05
    elif x>=1000 and x<5000:
        x = x-x*0.1
    else:
        x = x-x*0.15
    return x       
price = int(input("enter the amount of the product :"))
print(f"the final price is :  {discount(price):.2f} ")