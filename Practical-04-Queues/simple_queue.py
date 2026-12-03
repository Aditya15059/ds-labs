"""SIMPLE QUEUE USING ARRAY
Theory: FIFO queue inserts at REAR and removes at FRONT.
Algorithm: enqueue checks rear==MAX-1, initializes front if needed, increments
rear and stores. Dequeue checks empty, removes front and advances it; reset
both indices after last item. Peek reads front; display scans front..rear.
Complexity: enqueue/dequeue/peek O(1); display O(n); auxiliary O(1).
"""
MAX=5
queue=[None]*MAX
front=rear=-1

def enqueue(value):
    global front,rear
    if rear==MAX-1:
        print("Queue Overflow"); return
    if front==-1: front=0
    rear+=1; queue[rear]=value
    print(value,"inserted into the queue.")

def dequeue():
    global front,rear
    if front==-1 or front>rear:
        print("Queue Underflow"); return
    value=queue[front]; print(value,"deleted from the queue.")
    queue[front]=None; front+=1
    if front>rear: front=rear=-1

def peek():
    if front==-1 or front>rear: print("Queue is Empty")
    else: print("Front element:",queue[front])

def display():
    if front==-1 or front>rear: print("Queue is Empty"); return
    print("Queue elements:",*queue[front:rear+1])

if __name__=="__main__":
    while True:
        print("\n--- QUEUE MENU ---\n1. Enqueue\n2. Dequeue\n3. Peek\n4. Display\n5. Exit")
        choice=int(input("Enter your choice: "))
        if choice==1: enqueue(int(input("Enter value to insert: ")))
        elif choice==2: dequeue()
        elif choice==3: peek()
        elif choice==4: display()
        elif choice==5:
            print("Program terminated."); break
        else: print("Invalid choice. Please try again.")
