class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        trustDict = {i:set() for i in range(1, n + 1)}
        for a, b in trust:
            trustDict[a].add(b)
        
        trustNobody = set()
        for key, setVal in trustDict.items():
            if not setVal: trustNobody.add(key)
        
        for potentialJudge in list(trustNobody):
            cnt = 0
            for person, setVal in trustDict.items():
                if potentialJudge != person: 
                    if potentialJudge not in setVal:
                        break
                    else:
                        cnt += 1
                
            if cnt == n-1:
                return potentialJudge

        return -1 