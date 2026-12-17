class Solution:
    def replaceDigits(self, s: str) -> str:
        # Approach 1
        al = "abcdefghijklmnopqrstuvwxyz"
        res = ""
        for i in range(0,len(s)):
            if s[i].isdigit():
                res += al[ord(s[i-1]) - ord('a') + int(s[i])]
            else:
                res += s[i]
        return res