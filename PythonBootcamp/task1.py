print("welcom to the Roller Coster Ride")

bill = 0
height =  int(input("what is your height in cm? :"))

if height >= 120 :
    print("you can ride the rollercoaster ")
    age = int(input("What is your age? : "))
    if age <= 12 :
        bill = 5
        print("child tickets are $5")
    elif age <= 18 :
        bill = 7
        print(" Youth Tickets are $7")
    else :
        bill = 12
        print("Adults Tickets are $12")

    wants_photo = input("Do you want to have a photo take? Type y or yes nd n for No")

    if wants_photo == "y" :
        #add 3 to thier bill
        bill = bill + 3

    print(f"your final bill is {bill}")
else:
    print("Sorry you ha.ve to grow taller before you can ride.")