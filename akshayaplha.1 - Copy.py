n = int(input("Enter a num: "))
i = 1
res = 0
while i <= n/2:
    if n%i == 0:
        res += i
    i += 1
if n == res:
    print("perfect number")
else:
    print("Not a perfect number")
