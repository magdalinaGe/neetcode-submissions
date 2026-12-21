class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict={}
        dict[s]=sorted(s)
        dict[t]=sorted(t)
        if dict[s]==dict[t]:
            return True
        else:
            return False

