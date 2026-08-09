class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        maps = {}
        for i, n in enumerate(nums):
            maps[n] = i
        print(maps)
        for i in range(len(nums)):
            targ = target - nums[i]
            if targ in maps and i!= maps[targ]:
                return [i, maps[targ]]
        return None
