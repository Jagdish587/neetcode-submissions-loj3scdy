import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        if k == 1:
            return nums

        heap_list = []
    
        for index, value in enumerate(nums[:k]):
            heapq.heappush(heap_list, (-value, index, value))

        res = []
        res.append(heap_list[0][-1])

        for right_index in range(k, len(nums)):
            # remove elements out of window
            while heap_list[0][1] <= right_index - k:
                heapq.heappop(heap_list)

            # push current element to heap
            heapq.heappush(heap_list, (-nums[right_index], right_index, nums[right_index]))
            
            # should give max value
            res.append(heap_list[0][-1])
        
        return res