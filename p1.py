import random

class Solution:
    def thirdMax(self, nums):
        nums = list(set(nums))   
        if len(nums) < 3:
            return max(nums)     
        k = len(nums) - 3        
        return self.quicksort(nums, 0, len(nums)-1, k)

    def quicksort(self, arr, low, high, k):
        if low == high:
            return arr[low]
        pivot_index = self.partition(arr, low, high)
        if pivot_index == k:
            return arr[pivot_index]
        elif k < pivot_index:
            return self.quicksort(arr, low, pivot_index-1, k)
        else:
            return self.quicksort(arr, pivot_index+1, high, k)

    def partition(self, arr, low, high):
        pivot_index = random.randint(low, high)
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i+1], arr[high] = arr[high], arr[i+1]
        return i+1

# --- Test ---
s = Solution()
print(s.thirdMax([3, 2, 1]))         
