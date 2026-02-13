num = int(input("Enter a number: "))

binary = ""

while num > 0:
    remainder = num % 2
    temp = ""

    # Inner loop to place remainder at the front
    for i in range(len(binary)):
        temp += binary[i]

    binary = str(remainder) + temp
    num = num // 2

print("Binary value:", binary)
