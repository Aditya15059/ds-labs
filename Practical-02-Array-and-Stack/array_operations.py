"""ARRAY TRAVERSAL, INSERTION, DELETION, DISPLAY
Theory: indexed sequence; insertion/deletion at a position shift later values.
Algorithm: traverse indices; insertion validates, appends spare slot, shifts
right and writes value; deletion validates, shifts left and removes last slot.
Complexity (n items): traversal O(n)/O(1) auxiliary; insertion O(n) worst;
deletion O(n) worst. Python slicing for deletion allocates O(n) new storage.
"""
arr = [10, 20, 30, 40, 50]
while True:
    print("\n===== ARRAY OPERATIONS =====\n1. Traversal\n2. Insertion\n3. Deletion\n4. Display\n5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        for item in arr: print(item, end=" ")
        print()
    elif choice == 2:
        element = int(input("Enter element to insert: "))
        position = int(input("Enter position: "))
        if position < 0 or position > len(arr): print("Invalid position")
        else:
            arr.append(0)
            for i in range(len(arr)-1, position, -1): arr[i] = arr[i-1]
            arr[position] = element
            print("Element inserted successfully.")
    elif choice == 3:
        position = int(input("Enter position to delete: "))
        if position < 0 or position >= len(arr): print("Invalid position")
        else:
            for i in range(position, len(arr)-1): arr[i] = arr[i+1]
            arr = arr[:len(arr)-1]
            print("Element deleted successfully.")
    elif choice == 4: print("Array:", arr)
    elif choice == 5:
        print("Program terminated.")
        break
    else: print("Invalid choice.")
