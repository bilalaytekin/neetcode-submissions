class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        if n == 0:
            return 0

        num_decodings = [0 for digit in s]

        if s[-1] != '0':
            num_decodings[-1] = 1
        if n == 1:
            return num_decodings[0]
        
        num_decodings[-2] = (s[-2] != '0')*num_decodings[-1] + (10 <= int(s[n-2:]) <= 1 + ord('Z') - ord('A'))
        
        for i in range(n-3, -1, -1):
            if s[i] != '0':
                num_decodings[i] = num_decodings[i+1]
                if int(s[i:i+2]) <= 1 + ord('Z') - ord('A'):
                    num_decodings[i] += num_decodings[i+2]
        return num_decodings[0]
