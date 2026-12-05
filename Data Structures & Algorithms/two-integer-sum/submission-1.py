class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n1 = -1

        for num in nums:
            if (target - num) in nums:
                n1 = num

        if n1 == target/2:
            indices = [i for i,x in enumerate(nums) if x == n1]
            return indices

        return [nums.index(target - n1), nums.index(n1)]