class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        if ch in word:
            return word[(word.find(ch))::-1] + word[(word.find(ch) + 1)::]
        else:
            return word