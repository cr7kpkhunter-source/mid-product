num = int(input("Enter a number: "))

temp = num
count = 0

while temp > 0:
    count = count + 1
    temp = temp // 10

mid = count // 2
temp = num
i = 0

while i < mid:
    temp = temp // 10
    i = i + 1

if count % 2 == 0:
    a = temp % 10
    b = (temp // 10) % 10
    product = a * b
else:
    product = temp % 10

print("Middle product =", product)