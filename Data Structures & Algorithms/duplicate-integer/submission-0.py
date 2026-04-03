class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate = []
        clean = []
        for i in nums:
            if i not in clean:
                clean.append(i)
            else:
                duplicate.append(1)
        if len(duplicate) > 0:
            return True
        else:
            return False


nums = [1, 2, 3, 4]
check = Solution()
check.hasDuplicate(nums)