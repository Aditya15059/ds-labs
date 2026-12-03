"""MIN HEAP AND PRIORITY QUEUE TASK SCHEDULER
Theory: A min heap is a complete binary tree where each parent is no greater
than its children. A priority queue removes the smallest priority key first.
The sequence number preserves FIFO order for equal priorities.
Algorithm: insert at end and heapify up; delete root, move last item to root
and heapify down. Tasks are tuples (priority, insertion_order, task).
Complexity: heap insert/delete-min O(log n); display sorts a copy O(n log n)
time and O(n) extra space; heap storage O(n).
"""
class MinHeap:
    def __init__(self): self.heap=[]
    def insert(self,item):
        self.heap.append(item); i=len(self.heap)-1
        while i>0:
            p=(i-1)//2
            if self.heap[p]<=self.heap[i]: break
            self.heap[p],self.heap[i]=self.heap[i],self.heap[p]; i=p
    def delete_min(self):
        if not self.heap: return None
        minimum=self.heap[0]; last=self.heap.pop()
        if self.heap:
            self.heap[0]=last; self.heapify_down(0)
        return minimum
    def heapify_down(self,i):
        size=len(self.heap)
        while True:
            smallest=i; left=2*i+1; right=2*i+2
            if left<size and self.heap[left]<self.heap[smallest]: smallest=left
            if right<size and self.heap[right]<self.heap[smallest]: smallest=right
            if smallest==i: break
            self.heap[i],self.heap[smallest]=self.heap[smallest],self.heap[i]; i=smallest
    def is_empty(self): return not self.heap

class PriorityQueue:
    def __init__(self): self.min_heap=MinHeap(); self.order=0
    def add_task(self,task,priority):
        self.order+=1; self.min_heap.insert((priority,self.order,task))
        print("Task added successfully.")
    def execute_task(self):
        entry=self.min_heap.delete_min()
        if entry is None: print("No tasks scheduled.")
        else:
            priority,order,task=entry
            print("Executing task:",task); print("Priority:",priority)
    def display_tasks(self):
        if self.min_heap.is_empty(): print("No tasks scheduled."); return
        print("\nPending Tasks (Execution Order):")
        for priority,order,task in sorted(self.min_heap.heap):
            print("Task:",task,"| Priority:",priority)

if __name__=="__main__":
    pq=PriorityQueue()
    while True:
        print("\n--- PRIORITY QUEUE MENU ---\n1. Add Task\n2. Execute Highest-Priority Task\n3. Display Pending Tasks\n4. Exit")
        c=input("Enter your choice: ")
        if c=="1":
            task=input("Enter task name: ")
            try:
                priority=int(input("Enter priority (1 = highest): "))
                if priority<1: print("Priority must be 1 or greater.")
                else: pq.add_task(task,priority)
            except ValueError: print("Please enter a valid integer priority.")
        elif c=="2": pq.execute_task()
        elif c=="3": pq.display_tasks()
        elif c=="4": print("Scheduler terminated."); break
        else: print("Invalid choice. Please try again.")
