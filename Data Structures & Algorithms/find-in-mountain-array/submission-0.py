class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        l = 0
        r = mountainArr.length() - 1

        while l <= r: 
            mid = (l + r) // 2
            midVal = mountainArr.get(mid)

            leftVal = mountainArr.get(mid - 1) if mid - 1 >= 0 else 0
            rightVal = mountainArr.get(mid + 1) if mid + 1 < mountainArr.length() else 10**10

            if leftVal < midVal > rightVal: #This is the peak
                peak = mid
                break
            elif leftVal < midVal < rightVal:
                #Go right
                l = mid + 1
            else:
                #Go left
                r = mid - 1

        #Peak was found. Now check the left side of the mountain first ( want to return min for target )
        l = 0
        r = peak
        while l <= r:
            mid = (l + r) // 2
            midVal = mountainArr.get(mid)
            if midVal == target: 
                return mid
            elif midVal < target:
                #Go right
                l = mid + 1
            else:
                #Go left
                r = mid - 1

        #Peak was not found in left mountain. Check right side then
        l = peak
        r = mountainArr.length() - 1
        while l <= r:
            mid = (l + r) // 2
            midVal = mountainArr.get(mid)
            if midVal == target: 
                return mid
            elif midVal > target:
                #Go right
                l = mid + 1
            else:
                #Go left
                r = mid - 1
        
        return -1 #not found