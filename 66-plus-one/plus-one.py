class Solution(object):
    def plusOne(self, digits):
        s = 0
        arr = []
        for i in range(len(digits)):
            s = s * 10 + digits[i]
        s = s + 1
        while s > 0:
            r = s % 10
            arr.append(r)
            s = s // 10
        return arr[::-1]
