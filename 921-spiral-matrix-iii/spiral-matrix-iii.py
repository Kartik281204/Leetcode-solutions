class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int, cStart: int) -> list[list[int]]:
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        answer = [[rStart,cStart]]

        r = rStart 
        c = cStart

        visited = 1
        total = rows*cols

        step = 1
        direction = 0 

        while visited < total:
            dr,dc = directions[direction]

            for _ in range(step):

                r +=  dr
                c +=  dc

                if 0 <=r < rows and 0<= c< cols:
                    answer.append([r,c])
                    visited += 1 
            direction = (direction + 1)%4

            if direction == 0 or direction == 2:
                step += 1 
        return answer





