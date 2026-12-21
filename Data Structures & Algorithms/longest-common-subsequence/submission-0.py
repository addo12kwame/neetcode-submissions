class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        r, c = len(text1), len(text2)
        mem = {}
        def helper(f,s):
            if f == r or s == c:
                return 0
            if text1[f] == text2[s]:
                return 1 + helper(1 + f, 1 + s)
            if (f,s) in mem:
                return mem[(f,s)]
            
            mem[(f,s)] = max(helper(1 + f, s), helper(f, s+1))
            return mem[(f,s)]

        x = helper(0,0)
        print(x)
        return x
            
            

        