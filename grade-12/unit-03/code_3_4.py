def delay(distance):
    return distance / 300000

places = [["Moon", 384000], ["Mars, closest", 55000000],
          ["Mars, farthest", 400000000], ["Drone", 30]]
for name, distance in places:
    seconds = delay(distance)
    print(name + ":", round(seconds, 4), "seconds or", round(seconds / 60, 1), "minutes")
