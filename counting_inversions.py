import random
import matplotlib.pyplot as plt
import sys

sys.setrecursionlimit(20000)

# ==========================================
# 1. Divide & Conquer (True Inversion Count)
# ==========================================
def merge_and_count(arr, temp_arr, left, mid, right):
    i = left      # Left subarray index
    j = mid + 1   # Right subarray index
    k = left      # Merged subarray index
    inv_count = 0

    while i <= mid and j <= right:
        if arr[i] <= arr[j]:
            temp_arr[k] = arr[i]
            i += 1
        else:
            temp_arr[k] = arr[j]
            # Core Logic: If arr[i] > arr[j], then ALL remaining elements 
            # in the left subarray are also greater than arr[j].
            inv_count += (mid - i + 1)
            j += 1
        k += 1

    while i <= mid:
        temp_arr[k] = arr[i]
        i += 1
        k += 1
    while j <= right:
        temp_arr[k] = arr[j]
        j += 1
        k += 1
    for loop_var in range(left, right + 1):
        arr[loop_var] = temp_arr[loop_var]
        
    return inv_count

def merge_sort_and_count(arr, temp_arr, left, right):
    inv_count = 0
    if left < right:
        mid = (left + right) // 2
        inv_count += merge_sort_and_count(arr, temp_arr, left, mid)
        inv_count += merge_sort_and_count(arr, temp_arr, mid + 1, right)
        inv_count += merge_and_count(arr, temp_arr, left, mid, right)
    return inv_count

def get_true_inversions(arr):
    temp_arr = [0] * len(arr)
    return merge_sort_and_count(arr.copy(), temp_arr, 0, len(arr) - 1)

def insertion_sort_swaps(arr):
    A = arr.copy()
    swaps = 0
    for i in range(1, len(A)):
        key = A[i]
        j = i - 1
        while j >= 0 and A[j] > key:
            A[j + 1] = A[j]
            swaps += 1
            j -= 1
        A[j + 1] = key
    return swaps

def selection_sort_swaps(arr):
    A = arr.copy()
    swaps = 0
    for i in range(len(A)):
        min_idx = i
        for j in range(i + 1, len(A)):
            if A[j] < A[min_idx]:
                min_idx = j
        if min_idx != i:
            A[i], A[min_idx] = A[min_idx], A[i]
            swaps += 1
    return swaps

def quick_sort_swaps(arr):
    A = arr.copy()
    swaps = [0] # Use list to pass by reference in recursion
    
    def partition(low, high):
        pivot = A[high]
        i = low - 1
        for j in range(low, high):
            if A[j] <= pivot:
                i += 1
                A[i], A[j] = A[j], A[i]
                swaps[0] += 1
        A[i + 1], A[high] = A[high], A[i + 1]
        swaps[0] += 1
        return i + 1

    def qs(low, high):
        if low < high:
            pi = partition(low, high)
            qs(low, pi - 1)
            qs(pi + 1, high)
            
    qs(0, len(A) - 1)
    return swaps[0]


sizes = [10, 100, 200, 500, 1000, 2000, 3000, 4000, 5000, 7500, 10000]

results = {'True Inversions (D&C)': [], 'Insertion Swaps': [], 'Selection Swaps': [], 'Quick Swaps': []}

print(f"{'Size':<6} | {'True Inv (D&C)':<15} | {'Insertion Swaps':<16} | {'Selection Swaps':<16} | {'Quick Swaps':<12}")
print("-" * 75)

for size in sizes:
    data = [random.randint(0, 10000) for _ in range(size)]
    
    true_inv = get_true_inversions(data)
    ins_swaps = insertion_sort_swaps(data)
    sel_swaps = selection_sort_swaps(data)
    qs_swaps = quick_sort_swaps(data)
    
    results['True Inversions (D&C)'].append(true_inv)
    results['Insertion Swaps'].append(ins_swaps)
    results['Selection Swaps'].append(sel_swaps)
    results['Quick Swaps'].append(qs_swaps)
    
    print(f"{size:<6} | {true_inv:<15} | {ins_swaps:<16} | {sel_swaps:<16} | {qs_swaps:<12}")

# Plotting
# Subplots: Linear and Logarithmic Y-Axis
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Linear scale plot
ax1.plot(sizes, results['True Inversions (D&C)'], marker='x', label='True Inversions (Divide & Conquer)', color='blue', linewidth=3)
ax1.plot(sizes, results['Insertion Swaps'], marker='x', label='Insertion Sort Swaps', color='cyan', linestyle='--')
ax1.plot(sizes, results['Selection Swaps'], marker='x', label='Selection Sort Swaps', color='red')
ax1.plot(sizes, results['Quick Swaps'], marker='x', label='Quick Sort Swaps', color='green')
ax1.set_title('True Inversions vs Sorting Algorithm Swaps (Linear)')
ax1.set_xlabel('Array Size')
ax1.set_ylabel('Number of Inversions / Swaps')
ax1.legend()
ax1.grid(True, linestyle='--', alpha=0.7)

# Logarithmic scale plot
ax2.plot(sizes, results['True Inversions (D&C)'], marker='x', label='True Inversions (Divide & Conquer)', color='blue', linewidth=3)
ax2.plot(sizes, results['Insertion Swaps'], marker='x', label='Insertion Sort Swaps', color='cyan', linestyle='--')
ax2.plot(sizes, results['Selection Swaps'], marker='x', label='Selection Sort Swaps', color='red')
ax2.plot(sizes, results['Quick Swaps'], marker='x', label='Quick Sort Swaps', color='green')
ax2.set_yscale('log')
ax2.set_title('True Inversions vs Sorting Algorithm Swaps (log Y)')
ax2.set_xlabel('Array Size')
ax2.set_ylabel('Number of Inversions / Swaps (log scale)')
ax2.legend()
ax2.grid(True, linestyle='--', alpha=0.7)

plt.tight_layout()
plt.show()

