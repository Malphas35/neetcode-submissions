class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seenIdxs = {}
        for i, val in enumerate(nums):
            if target - val in seenIdxs:
                return [seenIdxs[target - val], i]
            seenIdxs[val] = i