class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        zeroes = 0
        first = -1
        second = -1
        for num in nums:
            if num == 0:
                zeroes +=1
                # continue
            num = abs(num)
            if num >= first:
                save = first
                first = num
                second = save
            elif first > num >= second:
                second = num
        
        if len(nums) - zeroes <=1:
            return 0

        return first * second * 10 ** 5