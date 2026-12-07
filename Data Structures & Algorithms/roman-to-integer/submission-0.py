class Solution:
    def romanToInt(self, s: str) -> int:
        number = 0
        i = 0
        while i < len(s):
            if i != len(s)-1:
                if s[i] == "I" and s[i+1] == "V":
                    number += 4
                    i+=2
                    continue
                elif s[i] == "I" and s[i+1] == "X":
                    number += 9
                    i+=2
                    continue
                elif s[i] == "X" and s[i+1] == "L":
                    number += 40
                    i+=2
                    continue
                elif s[i] == "X" and s[i+1] == "C":
                    number += 90
                    i+=2
                    continue
                elif s[i] == "C" and s[i+1] == "D":
                    number += 400
                    i+=2
                    continue
                elif s[i] == "C" and s[i+1] == "M":
                    number += 900
                    i+=2
                    continue
            if s[i] == "I":
                number += 1
            elif s[i] == "V":
                number += 5
            elif s[i] == "X":
                number += 10
            elif s[i] == "L":
                number += 50
            elif s[i] == "C":
                number += 100
            elif s[i] == "D":
                number += 500
            elif s[i] == "M":
                number += 1000
            i+=1
        return number
            
            