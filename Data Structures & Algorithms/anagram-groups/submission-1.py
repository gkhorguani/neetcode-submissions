class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        
        for s in strs:
            # calculate frequency for each string
            # anagrams will have same frequency
            # base don 26 letter english alphabet
            frequency = [0] * 26
            for char in s:
                frequency[ord(char) - ord('a')] += 1
            
            groups[tuple(frequency)].append(s)

        return list(groups.values())