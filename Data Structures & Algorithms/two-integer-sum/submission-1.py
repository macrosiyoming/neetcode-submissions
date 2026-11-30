class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictionary = {}
        for i, num in enumerate(nums):
            comp = target - num
            if num in dictionary:
                return [dictionary[num], i]
            dictionary[comp] = i