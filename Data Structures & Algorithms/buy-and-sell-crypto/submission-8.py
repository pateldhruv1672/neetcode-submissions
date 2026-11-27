class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        stk = []
        mini = 1000000
        prof = 0
        for i in prices:

            while stk and stk[-1]>=i:
                stk.pop()
 
            
            stk.append(i)
            if stk:
                prof = max(prof, stk[-1]-stk[0])

        
        return prof
        