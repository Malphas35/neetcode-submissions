class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqDict = {}
        heap = []
        for val in nums:
            freqDict[val] = 1 + freqDict.get(val, 0)

        for val in freqDict.keys():
            heapq.heappush(heap, (freqDict[val], val))
            if len(heap) > k:
                heapq.heappop(heap)

        returnList = []
        for i in range(0,k):
            returnList.append(heapq.heappop(heap)[1])

        return returnList
            