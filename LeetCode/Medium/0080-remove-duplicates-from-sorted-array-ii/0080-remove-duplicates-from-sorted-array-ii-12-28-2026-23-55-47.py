class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        count=1
        idx=1
        n=len(nums)

        for i in range(1, n):
        
            if nums[i]!=nums[idx-1]:
                nums[idx]=nums[i] 
                count=1
                idx+=1

            elif count==1:
                count=2
                nums[idx] = nums[i]
                idx+=1
        
        return idx