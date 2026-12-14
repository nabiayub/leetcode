# 1768. Merge Strings Alternately

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = ''
        shortest_word = min(word1, word2, key=len)
        longest_word = max(word1, word2, key=len)
        length = len(shortest_word)

        for i in range(length):
            res += word1[i] + word2[i]

        
        res += longest_word[length:]
        return res


            
            
            