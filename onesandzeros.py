def nob(n):
    o=0
    z=0
    while(n):
        if (n&1==1):
            o+=1
        else:
            z+=1
        n>>=1

    print("Ones =",o,"\nZeros =",z)

number = int(input("Enter a number: "))
nob(number)