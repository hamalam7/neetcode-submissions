class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for word in strs:
            size = len(word)
            parts.append(str(size)+ "%" + word)
        return "".join(parts)


    def decode(self, s: str) -> List[str]:
        decodedString = []
        i, j = 0, 1
        while i < len(s):
            while s[j] != '%':
                j += 1
            wordLength = int(s[i:j])
            word = s[j+1:j+1 + wordLength]
            decodedString.append(word)
            i = j + 1 + wordLength
            j = i + 1

        return decodedString

