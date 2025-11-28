from typing import List
import random

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # The k-th largest element is the same as (N - k)-th smallest in 0-indexed array
        target_index = len(nums) - k
        return self._quicksort(nums, 0, len(nums) - 1, target_index)

    # Randomized Lomuto Partition
    def _partition(self, arr: List[int], low: int, high: int) -> int:
        pivot_index = random.randint(low, high)
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]  # Move pivot to end
        pivot = arr[high]

        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def _quicksort(self, arr: List[int], low: int, high: int, k: int) -> int:
        if low == high:
            return arr[low]

        pivot_index = self._partition(arr, low, high)

        if pivot_index == k:
            return arr[pivot_index]
        elif k < pivot_index:
            return self._quicksort(arr, low, pivot_index - 1, k)
        else:
            return self._quicksort(arr, pivot_index + 1, high, k)



    nums = [3, 2, 1, 5, 6, 4]
    k = 2
    print("Kth largest:", Solution().findKthLargest(nums, k))  # Output: 5
