class Solution:
    def eval(self, val2, val1, operation):
        match operation:
            case '+':
                return val1 + val2
            case '-':
                return val1 - val2
            case '*':
                return val1 * val2
            case '/':
                return math.floor(val1/val2) if val1/val2 > 0 else math.ceil(val1/val2)
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
        tokens = tokens[::-1]
        print(6//-132)
        numbers = [int(tokens.pop()), int(tokens.pop())]
        for _ in range(len(tokens)):
            if tokens[-1] in ['+', '-', '*', '/']:
                numbers.append(
                    self.eval(
                        numbers.pop(),
                        numbers.pop(),
                        tokens.pop()
                        )
                )
            else:
                numbers.append(int(tokens.pop()))
        return numbers[0]