class Solution:
    def maximum69Number (self, num: int) -> int:
        x = str(num)
        new_num = ""
        c = 0
        for i in range(len(x)):
            if x[i] == "6" and c == 0:
                new_num += "9"
                c += 1
            else:
                new_num += x[i]
        
        return int(new_num)  