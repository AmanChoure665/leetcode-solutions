class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        a = ""
        for i in words:
            if i == i[::-1]:
                a = i
                break
        return a