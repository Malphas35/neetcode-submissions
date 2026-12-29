class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anaDict = {}
        for i, val in enumerate(strs):
            sortedVal = ''.join(sorted(val))
            if sortedVal in anaDict:
                anaDict[sortedVal].append(val)
            else:
                anaDict[sortedVal] = [val]
        return [*anaDict.values()]