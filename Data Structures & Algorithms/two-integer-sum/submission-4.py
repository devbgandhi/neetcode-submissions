class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # value -> index
        for i, val in enumerate(nums):
            need = target - val
            if need in seen:
                return [seen[need], i]
            seen[val] = i
        return [0]

        