#Purpose: An expedition planner that works out the traveller's details, food cost and number of equipment items.
#Spec: The function prepareExpedition takes a name, any number of equipment items, an optional duration, daily food cost and discount, and any extra named settings. It returns the details, the food cost after the discount and the number of items.
#Logic: *equipment collects the items and **settings collects any extra settings. If statements reject bad values. The food cost is duration times daily cost, minus the discount, so zero days gives zero cost.


def prepareExpedition(name, *equipment, duration=1, dailyFoodCost=10, discount=0, **settings):
    # reject bad values
    if duration < 0:
        print("Error: duration cannot be negative")
        return None
    if dailyFoodCost < 0:
        print("Error: daily food cost cannot be negative")
        return None
    if discount < 0 or discount > 100:
        print("Error: discount must be between 0 and 100")
        return None

    # food cost after the discount
    foodCost = duration * dailyFoodCost
    foodCost = foodCost - (foodCost * discount / 100)

    # traveller details
    details = {
        "name": name,
        "equipment": list(equipment),
        "settings": settings
    }
    itemCount = len(equipment)

    return details, foodCost, itemCount


#full expedition
details, foodCost, itemCount = prepareExpedition("Ammar", "Rope", "Torch", "Map", duration=3, dailyFoodCost=12, discount=10, destination="Mountains", transport="Horse")
print("Details:", details)
print("Food cost:", foodCost)
print("Number of items:", itemCount)
print()


#no equipment, defaults only
details, foodCost, itemCount = prepareExpedition("Sara")
print("Details:", details)
print("Food cost:", foodCost)
print("Number of items:", itemCount)
print()


#zero days means no food cost
details, foodCost, itemCount = prepareExpedition("Ali", "Tent", duration=0)
print("Zero days food cost:", foodCost)
print()


#bad values are rejected
prepareExpedition("Ben", duration=-2)
prepareExpedition("Ben", dailyFoodCost=-5)
prepareExpedition("Ben", discount=150)