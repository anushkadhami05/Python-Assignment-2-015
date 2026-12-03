for i in range(1, 6):
    print(i)
else:
    print("Loop finished without break")
for i in range(1, 6):
    if i == 3:
        break
else:
    print("This will not be printed")
