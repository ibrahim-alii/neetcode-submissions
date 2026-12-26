from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagram_map1 = defaultdict(list)
        anagram_map2 = defaultdict(list) 

        sorted_s = tuple(sorted(s))
        sorted_t = tuple(sorted(t))
        anagram_map1[sorted_s] = s
        anagram_map2[sorted_t] = t
        print(anagram_map1.keys())
        print(anagram_map2.keys())
        if anagram_map1.keys() == anagram_map2.keys():
            return True
        return False