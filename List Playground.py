
data = []
copied_list = []

while True:
    print("\n========== LIST METHOD PLAYGROUND ==========")
    print("1. append()")
    print("2. extend()")
    print("3. insert()")
    print("4. remove()")
    print("5. pop()")
    print("6. index()")
    print("7. count()")
    print("8. sort()")
    print("9. reverse()")
    print("10. copy()")
    print("11. clear()")
    print("12. View Lists")
    print("13. Exit")

    try:
        choice = int(input("Enter choice: "))
    except:
        print("Invalid input")
        continue

    # APPEND
    if choice == 1:
        print("\nappend(): Adds one item at the end of the list")
        print("Before:", data)
        val = input("Enter value to append: ")
        data.append(val)
        print("After :", data)

    # EXTEND
    elif choice == 2:
        print("\nextend(): Adds multiple items to the list")
        print("Before:", data)
        vals = input("Enter values (space separated): ").split()
        data.extend(vals)
        print("After :", data)

    # INSERT
    elif choice == 3:
        print("\ninsert(): Adds item at a specific index")
        print("Before:", data)
        pos = int(input("Enter index: "))
        val = input("Enter value: ")
        data.insert(pos, val)
        print("After :", data)

    # REMOVE
    elif choice == 4:
        print("\nremove(): Removes first occurrence of value")
        print("Before:", data)
        val = input("Enter value to remove: ")
        if val in data:
            data.remove(val)
            print("After :", data)
        else:
            print("Value not found")

    # POP
    elif choice == 5:
        print("\npop(): Removes item using index and returns it")
        print("Before:", data)
        if data:
            idx = int(input("Enter index to pop: "))
            if 0 <= idx < len(data):
                removed = data.pop(idx)
                print("Removed item:", removed)
                print("After :", data)
            else:
                print("Invalid index")
        else:
            print("List is empty")

    # INDEX
    elif choice == 6:
        print("\nindex(): Finds position of first occurrence")
        print("List:", data)
        val = input("Enter value: ")
        if val in data:
            print("Index =", data.index(val))
        else:
            print("Value not found")

    # COUNT
    elif choice == 7:
        print("\ncount(): Counts how many times value appears")
        print("List:", data)
        val = input("Enter value: ")
        print("Count =", data.count(val))

    # SORT
    elif choice == 8:
        print("\nsort(): Sorts list in ascending order")
        print("Before:", data)
        try:
            data.sort()
            print("After :", data)
        except:
            print("Sorting failed (mixed data types)")

    # REVERSE
    elif choice == 9:
        print("\nreverse(): Reverses list order")
        print("Before:", data)
        data.reverse()
        print("After :", data)

    # COPY
    elif choice == 10:
        print("\ncopy(): Creates a shallow copy of list")
        copied_list = data.copy()
        print("Original:", data)
        print("Copied  :", copied_list)

    # CLEAR
    elif choice == 11:
        print("\nclear(): Removes all elements from list")
        print("Before:", data)
        data.clear()
        print("After :", data)

    # VIEW
    elif choice == 12:
        print("\nMain List  :", data)
        print("Copied List:", copied_list)

    # EXIT
    elif choice == 13:
        print("Exiting playground")
        break

    else:
        print("Invalid choice")

