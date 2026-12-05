class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        operators = {"+", "-", "*", "/"}

        for token in tokens:
            if token in operators:
                # pop last 2 values from stack and do operation
                value_one = stack.pop()
                value_two = stack.pop()
                if token == "+":
                    stack.append(value_two + value_one)
                elif token == "-":
                    stack.append(value_two - value_one)
                elif token == "*":
                    stack.append(value_two * value_one)
                elif token == "/":
                    stack.append(int(value_two / value_one))
            else:
                value = int(token)
                stack.append(value)
        return stack[0]