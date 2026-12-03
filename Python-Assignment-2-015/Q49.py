i = 1
while i <= 5:
    print(i)
    i += 1
else:
    print("While loop finished without break")
i = 1
while i <= 5:
    if i == 3:
        break
    i += 1
else:
    print("This will not be printed")
