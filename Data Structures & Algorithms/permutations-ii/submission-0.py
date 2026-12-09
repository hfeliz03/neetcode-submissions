class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        mp = Counter(nums)
        res = []
        def helper(mp, perm):
            nonlocal res
            if not mp: 
                res.append(perm)
                return

            for key in mp.keys():
                curMp = mp.copy()
                curMp[key] -= 1
                if curMp[key] <= 0: 
                    del curMp[key]
                helper(curMp, perm + [key])
        
        res = []
        helper(mp, [])
        return res