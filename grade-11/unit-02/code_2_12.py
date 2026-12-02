readings = [12, 15, -1, 14, 0, 18]
total = 0
for flow in readings:
    if flow == -1:
        print("Missing reading, skipped")
        continue
    if flow == 0:
        print("Gate closed, stop adding")
        break
    total = total + flow
    print("Added", flow, "so total is", total)
print("Final total:", total)
