class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numdict = dict()

        for num in nums:
            if num not in numdict:
                numdict[num] = target - num
        
        for num in numdict:
            if numdict[num] in numdict.keys():
                if nums.index(num) == nums.index(numdict[num]):
                    if nums.count(num) > 1:
                        return [nums.index(num), nums.index(num, nums.index(num) + 1)]
                    else:
                        continue
                return [nums.index(num), nums.index(numdict[num])]

        return []
        
        