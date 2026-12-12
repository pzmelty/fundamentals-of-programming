bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]

def tolerance(limit):
    return lambda x: abs(x - 500) > limit

incorrect = list(filter(tolerance(10), bottles))

percentage = len(incorrect) / len(bottles) * 100

print("Bottle capacity:      500ml")
print("Filling tolerance:    2%")
print("Filled bottles:", *bottles, sep=" ")
print("Incorrectly filled:", int(percentage), "%")