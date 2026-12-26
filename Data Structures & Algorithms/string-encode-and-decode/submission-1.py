class Solution:

    def encode(self, strs: List[str]) -> str:
        word = ""
        for s in strs: 
            word += str(len(s)) + "#" + s
        print(word)
        return word

    def decode(self, s: str) -> List[str]:
        words, i = [], 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            print(length)
            print(s[j + i: j + i + length])
            words.append(s[j + 1: j + 1 + length])
            i = j + 1 + length
        return words
        
