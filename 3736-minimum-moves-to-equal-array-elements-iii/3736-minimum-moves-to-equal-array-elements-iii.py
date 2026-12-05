class Solution(object):
    def minMoves(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxNum = float('-inf')
        total = 0

        for num in nums:
            total += num
            maxNum = max(num, maxNum)

        return len(nums) * maxNum - total