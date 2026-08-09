class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        stuff = {}

        for num in nums:
            if num in stuff:
                stuff[num] = stuff[num] + 1
            else:
                stuff[num] = 1

        swapped = {}

        for key, value in stuff.items():
            if value in swapped:
                swapped[value].append(key)
            else:
                swapped[value] = [key]

        end_list = []

        for i in range(k):
            biggest = max(swapped)

            end_list.append(swapped[biggest].pop())

            if len(swapped[biggest]) == 0:
                swapped.pop(biggest)

        return end_list