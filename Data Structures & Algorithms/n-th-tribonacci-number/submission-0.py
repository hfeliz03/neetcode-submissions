class Solution:
    def tribonacci(self, n: int) -> int:
        tri = {0: 0, 1: 1, 2: 1}
        for i in range(3, n+1):
            tri[i] = tri[i-3] + tri[i-2] + tri[i-1]
        return tri[n]