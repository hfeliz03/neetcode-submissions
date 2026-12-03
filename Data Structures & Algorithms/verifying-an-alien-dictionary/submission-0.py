class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        letterOrder = {order[i]: i for i in range(len(order))}
        for i in range(1, len(words)):
            w1, w2 = words[i-1], words[i]
            minLen = min(len(w1), len(w2))
            sameChars = ""
            for j in range(minLen):
                if letterOrder[w1[j]] > letterOrder[w2[j]]: return False
                elif letterOrder[w1[j]] < letterOrder[w2[j]]: break
                else: sameChars += w1[j]
            if sameChars == w2 and len(w1) > len(w2): return False
        
        return True