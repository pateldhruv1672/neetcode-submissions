class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        stk = []
        mini = 1000000
        prof = 0
        for i in prices:

            while stk and stk[-1]>=i:
                prof = max(prof, stk[-1]-stk[0])
                stk.pop()
            
            
               


                
            
            stk.append(i)
            print(f"stk{stk}")
            mini = min(mini, i)

        if stk:
            return max(prof, stk[-1]-stk[0])
        return prof
        