class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        curr = []
        res = []
        nums.sort()

        def back_track(i):
            if i==len(nums):
                if curr not in res:
                    res.append(curr[:])
                return
            curr.append(nums[i])
            back_track(i+1)
            curr.pop()
            back_track(i+1)
        
        back_track(0)
        return res

            

        