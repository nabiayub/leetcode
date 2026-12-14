# 13. Roman to Integer
# class Solution:
#     def romanToInt(self, s: str) -> int:
#         romans = {
#             'I': 1,
#             'V': 5,
#             'X': 10,
#             'L': 50,
#             'C': 100,
#             'D': 500,
#             'M': 1000,
#         }
#         res = 0
#         length = len(s)
#         i = 0
#         while i < length:
#             letter = s[i]
#             if i < length-1 and romans[letter] < romans[s[i+1]]:
#                 
#                 res += romans[s[i+1]] - romans[letter]
#                 i += 2
#             else:
#                 res += romans[letter]
#                 i += 1
#                 
#         
#         return res
# ----------------------------------------------------------------
class Solution:
    def romanToInt(self, s: str) -> int:
        romans = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000,
        }
        res = 0

        for i in range(len(s)):
            if i < len(s)-1 and romans[s[i]] < romans[s[i+1]]:
                res -= romans[s[i]]
            else:
                res += romans[s[i]]
            
        return res

a = Solution()
print(a.romanToInt('MCMXCIV'))
            

        
        