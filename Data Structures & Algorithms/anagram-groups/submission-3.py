from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # hashMap = defaultdict(list)

        # for word in strs:
        #     freqMap = [0] * 26
        #     for char in word:
        #         freqMap[ord(char) - ord('a')] += 1
        #     hashMap[tuple(freqMap)].append(word)
            
        # return list(hashMap.values())
        hashMap = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            hashMap[key].append(word)

        return list(hashMap.values())
