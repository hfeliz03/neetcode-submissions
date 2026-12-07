class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        def dfs(arr, i, remainingK):
            if remainingK == 0:
                nonlocal res
                res.append(arr)
                return 
            if i > n:
                 return

            dfs(arr + [i], i + 1, remainingK - 1)
            dfs(arr, i + 1, remainingK)
            
        
        res = []
        dfs([], 1, k)
    
        return res