class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_hashmap = defaultdict(list)
        t_hashmap = defaultdict(list)
        for i in range(len(s)):
            s_hashmap[s[i]].append(1)
            t_hashmap[t[i]].append(1)
        print(s_hashmap.items())
        print(t_hashmap.items())

        if s_hashmap == t_hashmap:
            return True
        return False