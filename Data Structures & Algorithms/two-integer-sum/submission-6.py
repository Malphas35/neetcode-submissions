class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seenIdxs = {}
        for i, val in enumerate(nums):
            diff = target - val
            if diff in seenIdxs:
                return [seenIdxs[diff], i]
            seenIdxs[val] = i