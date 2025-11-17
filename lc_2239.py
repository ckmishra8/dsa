class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        closest = nums[0]

        for num in nums:
            if abs(num) < abs(closest):
                closest = num
        
        if closest < 0 and abs(closest) in nums:
            return abs(closest)
        return closest


obj = Solution()
print(obj.findClosestNumber([2, 1, -1]))
