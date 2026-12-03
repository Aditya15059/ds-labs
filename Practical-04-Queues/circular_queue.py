"""CIRCULAR QUEUE USING ARRAY
Theory: A circular queue treats the array as a ring; modulo arithmetic reuses
slots freed at the front.
Algorithm: full when (rear+1)%MAX==front. First enqueue sets both to zero;
later enqueue advances rear modulo MAX. Dequeue advances front modulo MAX,
or resets both indices when deleting the final element.
Complexity: enqueue/dequeue/peek O(1); display O(n); auxiliary O(1).
"""
MAX=5
queue=[None]*MAX
front=rear=-1

def enqueue(value):
    global front,rear
    if (rear+1)%MAX==front:
        print("Queue Overflow"); return
    if front==-1: front=rear=0
    else: rear=(rear+1)%MAX
    queue[rear]=value
    print(value,"inserted into the queue.")

def dequeue():
    global front,rear
    if front==-1:
        print("Queue Underflow"); return
    value=queue[front]; print(value,"deleted from the queue.")
    queue[front]=None
    if front==rear: front=rear=-1
    else: front=(front+1)%MAX

def peek():
    if front==-1: print("Queue is Empty")
    else: print("Front element:",queue[front])

def display():
    if front==-1: print("Queue is Empty"); return
    print("Queue elements:",end=" ")
    i=front
    while True:
        print(queue[i],end=" ")
        if i==rear: break
        i=(i+1)%MAX
    print()

if __name__=="__main__":
    while True:
        print("\n--- CIRCULAR QUEUE MENU ---\n1. Enqueue\n2. Dequeue\n3. Peek\n4. Display\n5. Exit")
        choice=input("Enter your choice: ")
        if choice=="1": enqueue(int(input("Enter value to insert: ")))
        elif choice=="2": dequeue()
        elif choice=="3": peek()
        elif choice=="4": display()
        elif choice=="5":
            print("Program terminated."); break
        else: print("Invalid choice. Please try again.")
