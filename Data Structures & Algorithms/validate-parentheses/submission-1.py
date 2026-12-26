class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap_brackets = {")" : "(", "]":"[", "}" : "{"}
        for c in s:
            if c in hashmap_brackets:
                if stack and stack[-1] == hashmap_brackets[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False 
        