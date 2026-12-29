class Solution:
    def minimumSum(self, num: int) -> int:
        sorted_num = sorted(list(str(num)))
        num1 = ""
        num2 = ""
        for i in range(4):
            if i == 0:
                num1 += sorted_num[i] + sorted_num[i+2]
            elif i == 1:
                num2 += sorted_num[i] + sorted_num[i+2]
        return int(num1) + int(num2)