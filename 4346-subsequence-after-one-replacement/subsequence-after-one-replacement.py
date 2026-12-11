class Solution: # Time = O(m) | Space = O(1)
    def canMakeSubsequence(self, s, t, i=0, j=0):
        for ch in t:
            if ch == s[j] or i == j: j += 1
            if ch == s[i]: i += 1; j = max(i, j)
            if j == len(s): return True
        return False  