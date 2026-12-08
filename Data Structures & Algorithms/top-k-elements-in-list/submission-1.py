from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = defaultdict(int)
        for num in nums:
            freqMap[num] += 1

        bucketCount = defaultdict(list)
        for num, count in freqMap.items():
            bucketCount[count].append(num)

        result = []
        for count in range(len(nums), 0, -1):
            for number in bucketCount[count]:
                result.append(number)
                if len(result) == k:
                    return result

        return result
        
        

        