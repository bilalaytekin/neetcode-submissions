class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        all_strings = []
        
        def generate(generated, level, used):
            nonlocal all_strings
            if not(0 <= level <= n - used):
                return
            if used == n:
                all_strings.append(generated)
                return
            generate(generated + '(', level + 1, used)
            generate(generated + ')', level - 1, used+1)

        generate("", 0, 0)
        return all_strings