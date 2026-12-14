# 2239. Find Closest Number to Zero

class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        smallest = nums[0]
        
        for i in nums:
            if abs(i) == abs(smallest):
                smallest = max(i, smallest)
            elif abs(i) < abs(smallest):
                smallest = i

        return smallest

a = [2,-1,1]
b = Solution()
print(b.findClosestNumber(a))