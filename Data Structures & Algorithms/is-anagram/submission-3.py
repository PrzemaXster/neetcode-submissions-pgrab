class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        charCount = []
        charCount2 = []

        for i in range(0,26):
            charCount.append(0)
            charCount2.append(0)

        for c in s:
            charCount[ord(c)-97] += 1
            

        for c in t:
            charCount2[ord(c)-97] += 1

        return charCount == charCount2
