class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqDict = {}
        returnList = []
        for i, val in enumerate(nums):
            if val in freqDict:
                freqDict[val] += 1
            else:
                freqDict[val] = 1
        
        for i in range(0,k):
            mostFreqNum = max(freqDict, key=freqDict.get)
            returnList.append(mostFreqNum)
            del freqDict[mostFreqNum]

        return returnList