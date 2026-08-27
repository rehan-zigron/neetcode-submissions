class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):# if length not match then return false .
            return False
        return sorted(s) == sorted(t) # if matches then return         