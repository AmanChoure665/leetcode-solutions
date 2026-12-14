class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        hashmap = {}
        for i in range(len(s)):
            if s[i] not in hashmap:
                hashmap[s[i]] = 1
            else:
                hashmap[s[i]] += 1

        if min(hashmap.values()) == max(hashmap.values()):
            return True
        else:
            return False
        