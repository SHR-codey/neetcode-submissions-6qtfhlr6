class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        list_ind = []
        for i in range(len(nums)):
            for j in range(1,len(nums)):
                if nums[i] + nums[j] == target and i != j:
                    list_ind.append(j)
                    list_ind.append(i)
        res = []
        for i in list_ind:
            if i not in res:
                res.append(i)
        r = sorted(res)
        
        return r
        

test = Solution()
tes = test.twoSum
tes([1,2,3,4,5],7)