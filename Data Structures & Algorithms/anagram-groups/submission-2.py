class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = defaultdict(list)
        result = []
        for s in strs:
            sortedS = tuple(sorted(s))
            anagram[sortedS].append(s)
        for value in anagram.values():
            result.append(value)
        return result