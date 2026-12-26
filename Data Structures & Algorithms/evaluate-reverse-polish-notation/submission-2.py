class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {
            "+" : lambda a, b: a + b,
            "-" : lambda a, b: a - b,
            "*" : lambda a, b: a * b,
            "/" : lambda a, b: int(a/b)
        }
        for value in tokens:
            if value in operators:
                num1 = int(stack.pop())
                num2 = int(stack.pop())
                answer = operators[value](num2, num1)
                print(answer)
                stack.append(answer)
            else:
                stack.append(value)
        return int(stack[0])