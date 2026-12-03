class Solution:
    def romanToInt(self, s: str) -> int:
        if len(s) == 0: return 0
        # "LVIIIIV"

        # 50 + 5 + 3 + 4
        symbol_to_val = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }
        
        total = 0

        for idx, ch in enumerate(s):
            if idx + 1 < len(s) and symbol_to_val[s[idx]] < symbol_to_val[s[idx+1]]:
                total -= symbol_to_val[s[idx]]
            else:
                total += symbol_to_val[s[idx]]
        return total