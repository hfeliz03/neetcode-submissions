class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        change5s = 0
        change10s = 0
        for bill in bills:
            if bill == 5: 
                change5s += 1
            elif bill == 10:
                if change5s > 0:
                    change5s -= 1
                    change10s += 1
                else: return False
            else:
                if (change10s > 0 and change5s > 0):
                    change10s -= 1
                    change5s -= 1
                elif change5s > 2:
                    change5s -= 3
                else: return False

        return True 