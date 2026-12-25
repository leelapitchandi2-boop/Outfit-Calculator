top_price = 0
bottom_price = 0
dress_price = 0


def top(current_tot):
    count = int(input("how many tops:"))
    for i in range(count):
        price = float(input(f"enter the price{i+1}:"))
        current_tot += price
    return current_tot


def bottom(current_tot):
    count = int(input("how many bottoms:"))
    for i in range(count):
        price = float(input(f"enter the price{i+1}:"))
        current_tot += price
    return current_tot


def dress(current_tot):
    count = int(input("how many dress:"))
    for i in range(count):
        price = float(input(f"enter the price{i+1}:"))
        current_tot += price
    return current_tot


def calculate():
    print("------------Calculating-----------")
    total = top_price + bottom_price + dress_price
    print("tops:",  top_price)
    print("bottoms:",  bottom_price)
    print("dress:",  dress_price)
    print("*********************")
    print("total sum of your fits:", total)
    print("Your outfit is ready")


print("--------------Welcome to outfit Calculator---------------")
print("---------------Let's calculate your outfits(tops/bottoms/dresses)--------------")

while True:
    outfit = input("enter outfit:").strip().lower()
    if outfit in ["top", "tops"]:
        top_price = top(top_price)
    elif outfit in ["bottom", "bottoms", "jeans", "jean", "skirt"]:
        bottom_price = bottom(bottom_price)
    elif outfit in ["kurti", "kurtis", "dress", "dresses"]:
        dress_price = dress(dress_price)
    else:
        print("bruhh......Try top, bottom, or dress.")

    fit_next = input("have another outfit(y/n):").strip().lower()
    if fit_next == "n":
        calculate()
        break
