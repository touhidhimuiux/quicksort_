import random

class Solution:
    def maximumProduct(self, nums):
        self.quicksort(nums, 0, len(nums) - 1)
        
        product1 = nums[-1] * nums[-2] * nums[-3]  
        product2 = nums[0] * nums[1] * nums[-1]    
        return max(product1, product2)

    def quicksort(self, arr, low, high):
        if low < high:
            pivot_index = self.partition(arr, low, high)
            self.quicksort(arr, low, pivot_index - 1)
            self.quicksort(arr, pivot_index + 1, high)

    def partition(self, arr, low, high):
        pivot_index = random.randint(low, high) 
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

# --- Test ---
s = Solution()
print(s.maximumProduct([1,2,3]))             # 6

