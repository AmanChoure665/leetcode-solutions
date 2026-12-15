class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        # approach 1
        # column1 = ord(coordinate1[0]) - ord('a')
        # row1 = ord(coordinate1[1])

        # column2 = ord(coordinate2[0]) - ord('a')
        # row2 = ord(coordinate2[1])

        # return ((row1 + column1) % 2 == 1) and ((row2 + column2) % 2 == 1)




        #approach 2
        first = ord(coordinate1[0]) + ord(coordinate1[1])
        second = ord(coordinate2[0]) + ord(coordinate2[1]) 

        return (first % 2) == (second % 2)