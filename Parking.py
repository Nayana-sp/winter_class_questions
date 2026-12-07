'''Question 1: Smart Parking Management System
Smart Parking Management System
Scenario:
A shopping mall wants to develop an automated parking management system.
The parking area has 50 slots. When a vehicle enters, the system assigns an available parking slot. When a vehicle exits, its slot becomes available.
Programming task:
Write a program to:
1.	Maintain the total number of parking slots.
2.	Accept vehicle entry requests.
3.	Allocate an available slot.
4.	Release a slot when a vehicle exits.
5.	Display the number of available slots.
6.	Display a message when parking is full.
'''



total_slots = 50
parking = [0] * total_slots

while True:
    print("\nSMART PARKING SYSTEM ")
    print("1. Vehicle Entry")
    print("2. Vehicle Exit")
    print("3. Display Available Slots")
    print("4. Exit")

    choice = int(input("Enter your choice: "))


    if choice == 1:

        if 0 not in parking:
            print("Parking Full!")

        else:
            for i in range(total_slots):
                if parking[i] == 0:
                    parking[i] = 1
                    print("Vehicle allocated to slot:", i + 1)
                    break

    
    elif choice == 2:

        slot = int(input("Enter slot number: "))

        if 1 <= slot <= total_slots:

            if parking[slot - 1] == 1:
                parking[slot - 1] = 0
                print("Slot released successfully!")

            else:
                print("Slot is already empty.")

        else:
            print("Invalid slot number.")

    
    elif choice == 3:

        available = parking.count(0)
        print("Available slots:", available)

    
    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
