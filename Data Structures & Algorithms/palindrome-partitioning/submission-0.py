class Solution:
    def partition(self, s: str) -> List[List[str]]:

        res = []
        curr  = []

        def backtrack(idx):
            
            if idx == len(s):
                res.append(curr.copy())
                return

            for i in range(idx,len(s)):
                sub = s[idx:i+1]
                if sub == sub[::-1]:
                   curr.append(sub)
                   backtrack(i+1)
                   curr.pop()
            return
        backtrack(0)
        return res