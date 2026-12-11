# recorded speed values
speeds = [48, 47, 54, 50, 42, 68, 39, 46]

# maximum allowed speed
limit = 50

# filters speeds higher than the limit
speed_too_high = list(filter(lambda x: x > limit, speeds))

# prints results
print("Recorded values:", ",".join(map(str, speeds)))
print("Speed too high:", ",".join(map(str, speed_too_high)))