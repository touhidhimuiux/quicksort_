import random

class SolutionQuicksort:
    def _dist(self, point):
        return point[0]**2 + point[1]**2

    def _partition(self, points, left, right):
        pivot_index = random.randint(left, right)
        points[pivot_index], points[right] = points[right], points[pivot_index]
        pivot = points[right]
        i = left - 1
        for j in range(left, right):
            if self._dist(points[j]) <= self._dist(pivot):
                i += 1
                points[i], points[j] = points[j], points[i]
        points[i+1], points[right] = points[right], points[i+1]
        return i + 1

    def kClosest(self, points, K):
        left, right = 0, len(points) - 1
        target = K - 1

        while left <= right:
            pivot_index = self._partition(points, left, right)
            if pivot_index == target:
                break
            elif pivot_index < target:
                left = pivot_index + 1
            else:
                right = pivot_index - 1
        
        return points[:K]

points = [[1,3],[-2,2],[2,1],[5,4],[3,0]]
K = 2
sol_qs = SolutionQuicksort()
print("Quicksort:", sol_qs.kClosest(points, K))
import heapq

class SolutionHeap:
    def kClosest(self, points, K):
       
        heap = []
        for x, y in points:
            dist = -(x**2 + y**2) 
            if len(heap) < K:
                heapq.heappush(heap, (dist, [x, y]))
            else:
                heapq.heappushpop(heap, (dist, [x, y]))
        return [p[1] for p in heap]

# --- Test Heap ---
points = [[1,3],[-2,2],[2,1],[5,4],[3,0]]
K = 2
sol_heap = SolutionHeap()
print("Heap:", sol_heap.kClosest(points, K))
