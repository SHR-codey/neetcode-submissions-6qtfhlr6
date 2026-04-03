class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        holding = 1
        for i in range(len(nums)):
            pos_i = i
            for j in range(len(nums)):
                if j == i:
                    pass
                else:
                    holding *= nums[j]
            res.append(holding)
            holding = 1
        return res