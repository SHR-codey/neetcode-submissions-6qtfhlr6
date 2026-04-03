class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_new = Counter(s)
        t_new = Counter(t)
        if s_new == t_new:
            return True
        else:
            return False
        