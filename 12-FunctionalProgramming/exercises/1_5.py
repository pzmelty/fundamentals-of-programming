# calculates average speed
def avg_speed(distance, hours, minutes):
    total_time = hours + minutes / 60
    return distance / total_time


# takes data from keyboard
distance = float(input("Enter distance in km: "))
hours = int(input("Enter number of travel hours: "))
minutes = int(input("Enter number of travel minutes: "))


# calculates and prints average speed
result = avg_speed(distance, hours, minutes)
print(f"Average speed: {result:.1f} km/h")