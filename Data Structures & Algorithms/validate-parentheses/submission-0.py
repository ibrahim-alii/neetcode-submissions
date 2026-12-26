class Solution:
    def isValid(self, s: str) -> bool:
        bracket_hashmap = {
            ")" : "(",
            "]" : "[",
            "}" : "{"
        }

        stack = []

        for c in s:
            if c in bracket_hashmap:
                if stack and stack[-1] == bracket_hashmap[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False 
    
            
        
        

        