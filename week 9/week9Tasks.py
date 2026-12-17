#Purpose: Analyses CityBikeGo bookings to understand customers and station activity.
#Spec: Uses sets for customers, tuples for bookings and dictionaries for station and customer totals, then prints a summary report.
#Logic: Sets remove duplicates and compare months, tuples store each booking, dictionaries add up bookings and hours.


# Phase 1

# data sets
customerListMonthOne = [
    "Ali", "Ben", "Ali", "Dana", "Cara", "Ben"
]

customerListMonthTwo = [
    "Ali", "Ella", "Ben", "Frank", "Cara", "Ben"
]

bookingData = [
    ("Ali", "StationA", "Weekday", 2),
    ("Ben", "StationB", "Weekend", 1),
    ("Ali", "StationA", "Weekday", 3),
    ("Cara", "StationC", "Weekday", 2),
    ("Ella", "StationB", "Weekend", 2)
]

loyalCustomers = {"Ali", "Cara"}

#phase 2
# converting customers into sets to remove duplicates

uniqueCustomerLists = set(customerListMonthOne).union(set(customerListMonthTwo))
print(uniqueCustomerLists)



# classifying customers

# I am using set difference to see the customers that were present in one month only.

onlyCameMonthOne = set(customerListMonthOne) - set(customerListMonthTwo)

onlyCameMonthTwo = set(customerListMonthTwo) - set(customerListMonthOne)

print("These people came in month 1 only =", onlyCameMonthOne)
print("These people came in month 2 only =", onlyCameMonthTwo)

#I am using intersection to see the common customer in both months

common = set(customerListMonthOne).intersection(set(customerListMonthTwo))
print ("The list of common people are:", common)

# checking how the sets relate
print("Loyal customers all came in month 2:", loyalCustomers.issubset(set(customerListMonthTwo)))
print("Month 2 contains all loyal customers:", set(customerListMonthTwo).issuperset(loyalCustomers))
print("Month 1 only and month 2 only share nobody:", onlyCameMonthOne.isdisjoint(onlyCameMonthTwo))
print()


# Phase 3 - tuples for booking records
firstBooking = bookingData[0]
print("First booking customer:", firstBooking[0])
print("First booking station:", firstBooking[1])

customerId, stationName, dayType, durationHours = firstBooking
print("Unpacked:", customerId, stationName, dayType, durationHours, "hours")

# set of tuples removes any duplicate bookings
uniqueBookings = set(bookingData)
print("Number of unique bookings:", len(uniqueBookings))
print()


# Phase 4 - dictionaries for aggregation
stationBookings = {}
stationCustomers = {}
customerHours = {}

for customerId, stationName, dayType, durationHours in bookingData:
    stationBookings[stationName] = stationBookings.get(stationName, 0) + 1
    stationCustomers.setdefault(stationName, set()).add(customerId)
    customerHours[customerId] = customerHours.get(customerId, 0) + durationHours

print("Bookings per station:", stationBookings)
print("Customers per station:", stationCustomers)
print("Hours per customer:", customerHours)

# update adds a late booking for Dana
customerHours.update({"Dana": 1})
print("After update:", customerHours)

# pop removes Dana again
removedHours = customerHours.pop("Dana")
print("Popped Dana's hours:", removedHours)

# copy, then popitem and clear on the copy only
hoursCopy = customerHours.copy()
lastItem = hoursCopy.popitem()
print("Popitem removed:", lastItem)
hoursCopy.clear()
print("Cleared copy:", hoursCopy)

# fromkeys gives every customer a starting ride count of 0
rideCounts = dict.fromkeys(uniqueCustomerLists, 0)
for booking in bookingData:
    rideCounts[booking[0]] = rideCounts[booking[0]] + 1
print("Rides per customer:", rideCounts)

# converting dictionary parts into lists and sets
stationNames = list(stationBookings.keys())
hourValues = list(customerHours.values())
stationItems = set(stationBookings.items())
print("Station names list:", stationNames)
print("Hour values list:", hourValues)
print("Station items set:", stationItems)

# converting the set of tuples back into a dictionary
stationsAgain = dict(stationItems)
print("Set of tuples back to dictionary:", stationsAgain)

# converting a set to a tuple
customerTuple = tuple(sorted(uniqueCustomerLists))
print("Customers as a tuple:", customerTuple)
print()


# Phase 5 - summary report
mostBookings = max(stationBookings.values())
busiestStations = [name for name in stationBookings if stationBookings[name] == mostBookings]

print("===== CityBikeGo Summary Report =====")
print("Total unique customers:", len(uniqueCustomerLists))
print("New customers:", sorted(onlyCameMonthTwo))
print("Regular customers:", sorted(common))
print("Inactive customers:", sorted(onlyCameMonthOne))
print("Station activity:")
for stationName, bookings in stationBookings.items():
    print(" ", stationName, "-", bookings, "bookings,", len(stationCustomers[stationName]), "customers")
print("Busiest station(s):", busiestStations, "with", mostBookings, "bookings")


# Phase 6 - reflection
# Sets were used for customers because they remove duplicates and make comparing months easy with union, intersection and difference.
# Tuples were used for bookings because a booking should not change once it is made, and they can be unpacked into clear names.
# Dictionaries were used for stations and customers because they link a name to a total that can be updated quickly.
# A limitation is that sets do not keep order, so the report sorts them before printing.
# Two stations can tie for the most bookings, so the report lists every station with the top count.