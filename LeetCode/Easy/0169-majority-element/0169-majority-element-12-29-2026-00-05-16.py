class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        
        res = -1
        cnt = 0
        for i in nums:

            if res!=i:
                if cnt==0:
                    res=i
                    cnt=1
                else:
                    cnt-=1
            else:
                cnt+=1

        return res
                