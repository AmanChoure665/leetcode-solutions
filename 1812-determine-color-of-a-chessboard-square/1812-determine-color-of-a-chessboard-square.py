class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        # if (coordinates[0] in "aceg" and int(coordinates[1]) % 2 != 0) or (coordinates[0] in "bdfh" and int(coordinates[1]) % 2 == 0):
        #     return False
        # else:
        #     return True


        # approach 2
        column = ord(coordinates[0]) - ord('a')
        row = ord(coordinates[1])
        return (row + column) % 2 != 1