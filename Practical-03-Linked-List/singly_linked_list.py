"""SINGLY LINKED LIST OPERATIONS
Theory: nodes store data and a next reference; HEAD points to first node.
Algorithm: beginning insertion links new node before HEAD; end insertion
walks to last node; positional insertion links after previous node. Deletion
bypasses the removed node; traversal follows next until None.
Complexity (n nodes): beginning insert/delete O(1); end/position operations
and traversal O(n) worst; O(1) auxiliary space per operation.
"""
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

def insert_at_beginning(head,value):
    new=Node(value); new.next=head
    return new

def insert_at_end(head,value):
    new=Node(value)
    if head is None: return new
    temp=head
    while temp.next is not None: temp=temp.next
    temp.next=new
    return head

def insert_at_position(head,value,pos):
    if pos<1:
        print("Invalid position."); return head
    new=Node(value)
    if pos==1:
        new.next=head
        return new
    temp=head
    for _ in range(pos-2):
        if temp is None:
            print("Invalid position."); return head
        temp=temp.next
    if temp is None:
        print("Invalid position."); return head
    new.next=temp.next
    temp.next=new
    return head

def delete_from_beginning(head):
    if head is None:
        print("List is empty."); return head
    temp=head; head=head.next; temp.next=None
    return head

def delete_from_end(head):
    if head is None:
        print("List is empty."); return head
    if head.next is None: return None
    temp=head
    while temp.next.next is not None: temp=temp.next
    temp.next=None
    return head

def delete_at_position(head,pos):
    if head is None:
        print("List is empty."); return head
    if pos<1:
        print("Invalid position."); return head
    if pos==1: return head.next
    temp=head
    for _ in range(pos-2):
        if temp is None or temp.next is None:
            print("Invalid position."); return head
        temp=temp.next
    if temp is None or temp.next is None:
        print("Invalid position."); return head
    temp.next=temp.next.next
    return head

def traverse(head):
    if head is None:
        print("List is empty."); return
    temp=head
    while temp is not None:
        print(temp.data,end="")
        if temp.next is not None: print(" -> ",end="")
        temp=temp.next
    print(" -> None")

if __name__=="__main__":
    head=None
    while True:
        print("\n----- Singly Linked List -----\n1. Insert at Beginning\n2. Insert at End\n3. Insert at Position\n4. Delete from Beginning\n5. Delete from End\n6. Delete at Position\n7. Traverse\n8. Exit")
        choice=int(input("Enter your choice: "))
        if choice==1:
            head=insert_at_beginning(head,int(input("Enter value: "))); print("Node inserted successfully.")
        elif choice==2:
            head=insert_at_end(head,int(input("Enter value: "))); print("Node inserted successfully.")
        elif choice==3:
            value=int(input("Enter value: ")); pos=int(input("Enter position: ")); head=insert_at_position(head,value,pos)
        elif choice==4: head=delete_from_beginning(head)
        elif choice==5: head=delete_from_end(head)
        elif choice==6: head=delete_at_position(head,int(input("Enter position: ")))
        elif choice==7: traverse(head)
        elif choice==8:
            print("Program terminated."); break
        else: print("Invalid choice. Please try again.")
