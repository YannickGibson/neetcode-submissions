from enum import IntEnum

class State(IntEnum):
    Right = 0
    Down = 1
    Left = 2
    Up = 3

class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        M, N = len(matrix), len(matrix[0])
        hl, vt = -1, 0  # inclusive
        hr, vb = N, M  # exclusive

        res = []

        state = State.Right
        while hl < hr and vt < vb:
            match state:
                case State.Right:
                    y = vt
                    for x in range(hl + 1, hr):  # Skip first one to avoid duplications
                        res.append(matrix[y][x])
                    hl += 1
                case State.Down:
                    x = hr - 1
                    for y in range(vt + 1, vb):
                        res.append(matrix[y][x])
                    vt += 1
                case State.Left:
                    y = vb - 1
                    for x in reversed(range(hl, hr - 1)):
                        res.append(matrix[y][x])
                    hr -= 1
                case State.Up:
                    x = hl
                    for y in reversed(range(vt, vb - 1)):
                        res.append(matrix[y][x])
                    vb -= 1
            state = State((state + 1) % len(State))
        return res

            