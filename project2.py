# PATTERN MENU GERERATOR ---->
while True:
    print("**********PATTERN MENU GENERATOR**********")
    print("1. Pyramid")
    print("2. Inverted Pyramid")
    print("3. Diamond")
    print("4. Right angle triangle")
    print("5. Inverted right triangle")
    print("6. Left Aligned Triangle")
    print("7. Square pattern")
    print("8. Number +Star pattern")
    print("9. Butterfly star pattern")
    print("10. Exit")
    choice=int(input("Enter your choice buddy(1-10):"))

    if choice == 10:
        print("Program exited successfully.")
        break

    x = int(input("Enter size of the pattern: "))
# pyramid
    if choice==1:
        for i in range (1,x+1):
            print(" "* (x-i)+"* "*i)
# Inverted pyramid
    elif choice==2:
        for i in range (x,0,-1):
            print(" "* (x-i)+"* "*i)
# Diamond
    elif choice==3:
        # upper part
        for i in range (1,x+1):
            print(" "*(x-i)+"* "*i)
        # lower part
        for i in range (x-1,0,-1):
            print(" "*(x-i)+"* "*i)
# Right angle triangle
    elif choice==4:
        for i in range(1,x+1):
            print("*" *i)
# Inverted right triangle
    elif choice==5:
        for i in range(x,0,-1):
            print("*" * i)
        
# left Aligned Triangle
    elif choice == 6:
        for i in range(1, x + 1):
            print(" "* (x - i) + "*" * i)
# Square pattern
    elif choice==7:
        for i in range(x):
            print("* " * x)
# Number +Star pattern
    elif choice==8:
        for i in range (1,x+1):
            print("*"*i,i)
# Butterfly star pattern
        # upper part
    elif choice==9:
        for i in range(1, x + 1):
            print("*" * i + " " * (2 * (x - i)) + "*" * i)

        # Lower half
        for i in range(x, 0, -1):
            print("*" * i + " " * (2 * (x - i)) + "*" * i)


    else:
        print("Invalid choice! Please select 1-4.")
