class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        charMap = {}
        for char in s:
            if char in charMap:
                charMap[char] = charMap[char] + 1
            else:
                charMap[char] = 1

        for char in t:
            if char in charMap:
                charMap[char] = charMap[char] - 1
            else:
                return False
        
        return all(count == 0 for count in charMap.values())
        