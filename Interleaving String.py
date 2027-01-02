class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3): return False
        if len(s2) > len(s1): s1, s2 = s2, s1
        row = [True] + [False] * len(s2)
        for i in range(len(s1) + 1):
            for j in range(len(s2) + 1):
                if i or j: row[j] = (i > 0 and row[j] and s1[i - 1] == s3[i + j - 1]) or (j > 0 and row[j - 1] and s2[j - 1] == s3[i + j - 1])
        return row[-1]
