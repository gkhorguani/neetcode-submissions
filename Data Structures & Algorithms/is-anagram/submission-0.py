class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Convert both strings into english alphabet based frequencies
        # Then compare those frequencies - anagrams should have same 26 letter frequencies

        frequency_s = [0] * 26
        frequency_t = [0] * 26

        for c in s:
            frequency_s[ord(c) - ord('a')] += 1

        for c in t:
            frequency_t[ord(c) - ord('a')] += 1

        return frequency_s == frequency_t