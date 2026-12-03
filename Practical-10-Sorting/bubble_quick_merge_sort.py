"""BUBBLE SORT, QUICK SORT AND MERGE SORT
Theory: Bubble repeatedly swaps adjacent out-of-order values. Quick Sort
partitions around a pivot and recursively sorts partitions. Merge Sort
recursively divides and merges sorted halves.
Algorithm: Bubble compares adjacent pairs over passes with early exit;
Quick uses last item as pivot, forms <=pivot and >pivot lists, recursively
sorts them; Merge splits at midpoint, sorts halves and merges by comparing
their front elements, then appends leftovers.
Complexity: Bubble best O(n), average/worst O(n^2), auxiliary O(1).
Quick average/best O(n log n), worst O(n^2); list-building version uses
O(n) extra list storage per level and O(n) worst recursion depth.
Merge O(n log n) all cases; O(n) auxiliary list storage and O(log n) stack.
"""
def bubble_sort(arr):
    n=len(arr)
    for i in range(n-1):
        swapped=False
        for j in range(n-i-1):
            if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]; swapped=True
        if not swapped: break
    return arr
def quick_sort(arr):
    if len(arr)<=1: return arr
    pivot=arr[-1]; left=[]; right=[]
    for x in arr[:-1]:
        if x<=pivot: left.append(x)
        else: right.append(x)
    return quick_sort(left)+[pivot]+quick_sort(right)
def merge_sort(arr):
    if len(arr)<=1: return arr
    mid=len(arr)//2
    return merge(merge_sort(arr[:mid]),merge_sort(arr[mid:]))
def merge(left,right):
    result=[]; i=j=0
    while i<len(left) and j<len(right):
        if left[i]<=right[j]: result.append(left[i]); i+=1
        else: result.append(right[j]); j+=1
    result.extend(left[i:]); result.extend(right[j:])
    return result
if __name__=="__main__":
    while True:
        print("\n--- SORTING ALGORITHMS ---\n1. Bubble Sort\n2. Quick Sort\n3. Merge Sort\n4. Exit")
        choice=int(input("Enter your choice: "))
        if choice==4: print("Program terminated."); break
        if choice in (1,2,3):
            n=int(input("Enter number of elements: "))
            arr=list(map(int,input("Enter elements: ").split()))
            if len(arr)!=n: print("Please enter exactly",n,"elements."); continue
            if choice==1: print("Sorted Array using Bubble Sort:",bubble_sort(arr.copy()))
            elif choice==2: print("Sorted Array using Quick Sort:",quick_sort(arr.copy()))
            else: print("Sorted Array using Merge Sort:",merge_sort(arr.copy()))
        else: print("Invalid choice!")
