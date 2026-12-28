class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        idx=0
        n = len(nums)
        
        for i in range(n):
            
            if nums[i]!=val:
                nums[idx]=nums[i]
                idx+=1
        for i in range(idx, n):
            nums[i] = val
        return idx