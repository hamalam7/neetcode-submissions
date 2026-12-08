class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}
        for i, n in enumerate(nums):
            x = target - n
            if x in count:
                return [count[x], i]
            count[n] = i
            
        