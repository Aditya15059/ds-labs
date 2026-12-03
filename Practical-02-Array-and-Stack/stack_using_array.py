"""STACK IMPLEMENTATION USING ARRAY
Theory: Stack follows LIFO. TOP marks the newest item; PUSH inserts, POP
removes, PEEK views top, DISPLAY prints top to bottom.
Algorithm: PUSH checks full then increments TOP and stores; POP checks empty
then returns/removes TOP; PEEK reads TOP; DISPLAY scans TOP down to zero.
Complexity: PUSH/POP/PEEK O(1) time and O(1) auxiliary space; DISPLAY O(n)
time and O(1) auxiliary space; stack storage O(MAX).
"""
MAX=5
stack=[None]*MAX
top=-1

def push(stack, top, max_size, item):
    if top == max_size-1: print("Stack Overflow")
    else:
        top += 1
        stack[top]=item
        print("Element inserted successfully")
    return top

def pop(stack, top):
    if top == -1: print("Stack Underflow")
    else:
        item=stack[top]
        stack[top]=None
        top -= 1
        print("Deleted element:", item)
    return top

def peek(stack, top):
    if top == -1: print("Stack is empty")
    else: print("Top element:", stack[top])

def display(stack, top):
    if top == -1: print("Stack is empty")
    else:
        print("Stack elements:")
        i=top
        while i>=0:
            print(stack[i])
            i-=1

if __name__=="__main__":
    while True:
        print("\n----- STACK MENU -----\n1. Push\n2. Pop\n3. Peek\n4. Display\n5. Exit")
        choice=int(input("Enter your choice: "))
        if choice==1: top=push(stack,top,MAX,int(input("Enter element to insert: ")))
        elif choice==2: top=pop(stack,top)
        elif choice==3: peek(stack,top)
        elif choice==4: display(stack,top)
        elif choice==5:
            print("Program terminated.")
            break
        else: print("Invalid choice! Please try again.")
