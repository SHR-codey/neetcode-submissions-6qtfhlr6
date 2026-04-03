class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        clean = []
        dups = []
        for i in nums:
            if i not in clean:
                clean.append(i)
            else:
                dups.append(i)
        if len(dups) > 0:
            return True
        else:
            return False

test = Solution()
test.hasDuplicate([1,2,3,4,4])