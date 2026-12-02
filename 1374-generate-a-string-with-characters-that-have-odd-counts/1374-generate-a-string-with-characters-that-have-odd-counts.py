class Solution:
    def generateTheString(self, n: int) -> str:
        return "".join("a"*n) if n%2 != 0 else "".join("a"*(n-1) + "b")