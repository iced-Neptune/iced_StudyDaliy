p=int(input("Enter the value of p: "))

for i in range (1,p):
    print(f'{i}^2={i**2%p} mod{p}',)