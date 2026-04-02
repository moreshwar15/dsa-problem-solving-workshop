# WAP to accept value of A, B, C and find max value

A = int(input("Enter value of A: "))
B = int(input("Enter value of B: "))
C = int(input("Enter value of C: "))

if A > B:
    if A > C:
        print("Maximum value is:", A)
    else:
        print("Maximum value is:", C)
else:
    if B > C:
        print("Maximum value is:", B)
    else:
        print("Maximum value is:", C)