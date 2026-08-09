class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_hash = {}
        for i in range(len(nums)):
            if nums[i] not in num_hash:
                num_hash[nums[i]] = 1
            else:
                return True
        return False