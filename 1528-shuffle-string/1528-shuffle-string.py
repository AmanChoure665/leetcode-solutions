class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        res = ""
        for i, c in sorted(zip(indices, s)):
            res += c
        return res