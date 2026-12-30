from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Count each number occirence in the list (nums)
        counted_numbers = Counter(nums)
        
        # Initialize the emoty heap
        heap = []

        # walk through the number counts
        for number, count in counted_numbers.items():
            # Leverage min-heap to sort by each number count
            # storead as a tuple (count, number)
            # "count" is the "sort by" key
            heapq.heappush(heap, (count, number))
            
            # Remove tuple with smallest score
            if len(heap) > k:
                heapq.heappop(heap)

        # Extract and return only numbers from the heap touples
        return [number for score, number in heap]