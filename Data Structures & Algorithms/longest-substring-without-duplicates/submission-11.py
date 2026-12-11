class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        count = 0
        l = 0
        wordSet = set()


        for r in range(len(s)):
            while s[r] in wordSet:
                wordSet.remove(s[l])
                l+=1
            wordSet.add(s[r])
            count = max(count, r - l + 1)
  




        return count


        