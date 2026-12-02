marks = 24      # marks on the encoder disc
limit = 150     # the elbow must not pass 150 degrees

per_mark = 360 / marks
for count in [2, 6, 9, 10, 11]:
    angle = count * per_mark
    if angle > limit:
        print(count, angle, "Past the limit. Stop the motor.")
    else:
        print(count, angle, "Safe. Keep turning.")
