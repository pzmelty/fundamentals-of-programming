import matplotlib.pyplot as plt

temperatures = {
    "Krakow": 7,
    "Warszawa": -2,
    "Sopot": 4,
    "Koszalin": -1,
    "Opole": 3
}

cities = list(map(lambda x: x, temperatures.keys()))
temps = list(map(lambda x: temperatures[x], temperatures))

plt.bar(cities, temps)

plt.title("Temperatures in cities")
plt.xlabel("Cities")
plt.ylabel("Temperature (°C)")

plt.show()