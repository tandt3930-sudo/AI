def dirt_membership(dirt):
    if dirt <= 25:
        low = 1
    elif dirt <= 50:
        low = (50 - dirt) / 25
    else:
        low = 0
    if dirt <= 25 or dirt >= 75:
        medium = 0
    elif dirt <= 50:
        medium = (dirt - 25) / 25
    else:
        medium = (75 - dirt) / 25
    if dirt <= 50:
        high = 0
    elif dirt <= 75:
        high = (dirt - 50) / 25
    else:
        high = 1
    return low, medium, high
def quantity_membership(quantity):
    if quantity <= 2:
        small = 1
    elif quantity <= 5:
        small = (5 - quantity) / 3
    else:
        small = 0
    if quantity <= 2 or quantity >= 8:
        medium = 0
    elif quantity <= 5:
        medium = (quantity - 2) / 3
    else:
        medium = (8 - quantity) / 3
    if quantity <= 5:
        large = 0
    elif quantity <= 8:
        large = (quantity - 5) / 3
    else:
        large = 1
    return small, medium, large
def fuzzy_rules(dirt, quantity):
    very_short = 15
    short = 25
    medium = 40
    long = 55
    very_long = 70
    low, med, high = dirt_membership(dirt)
    small, medium_q, large = quantity_membership(quantity)
    r1 = min(low, small)
    r2 = min(low, medium_q)
    r3 = min(low, large)
    r4 = min(med, small)
    r5 = min(med, medium_q)
    r6 = min(med, large)
    r7 = min(high, small)
    r8 = min(high, medium_q)
    r9 = min(high, large)
    numerator = (
        r1 * very_short +
        r2 * short +
        r3 * medium +
        r4 * short +
        r5 * medium +
        r6 * long +
        r7 * medium +
        r8 * long +
        r9 * very_long
    )
    denominator = (
        r1 + r2 + r3 + r4 + r5 +
        r6 + r7 + r8 + r9
    )
    if denominator == 0:
        return 0
    washing_time = numerator / denominator
    return washing_time
print(" FUZZY LOGIC WASHING MACHINE SYSTEM")
print("\nEnter Dirt Level (0 to 100)")
dirt = float(input("Dirt Level: "))
print("\nEnter Clothes Quantity (1 to 10 kg)")
quantity = float(input("Clothes Quantity: "))
if dirt < 0 or dirt > 100:
    print("\nInvalid Dirt Level!")
    print("Please enter a value between 0 and 100.")
elif quantity < 1 or quantity > 10:
    print("\nInvalid Clothes Quantity!")
    print("Please enter a value between 1 and 10 kg.")
else:
    result = fuzzy_rules(dirt, quantity)
    print("       WASHING MACHINE RESULT")
    print("Dirt Level:", dirt)
    print("Clothes Quantity:", quantity, "kg")
    print("Washing Time:", round(result, 2), "minutes")