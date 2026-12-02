import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
units = [620, 580, 540, 610, 820, 450]

plt.bar(months, units)
plt.ylim(0, 1000)
plt.xlabel("Month of 2026")
plt.ylabel("Electricity used (units)")
plt.title("School electricity use, January to June (6 bills)")
plt.figtext(0.01, 0.01, "Source: the school's electricity bills")
plt.show()
