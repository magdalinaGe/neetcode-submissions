class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        dict={}

        for i in range(len(nums)):
            leftover=target-nums[i]

            if leftover in dict:
                return[dict[leftover],i] 
            dict[nums[i]]=i

            
        