class Solution:
    def isValid(self, s: str) -> bool:
        cl_to_op = {
            ")": "(",
            "]": "[",
            "}": "{"
        }   
        op = set(cl_to_op.values())

        stack = []
        for c in s:
            if c in op:
                stack.append(c)
            else:
                if len(stack) == 0:
                    return False
                maybe_opening = stack.pop()
                if cl_to_op[c] != maybe_opening:
                    return False

        return len(stack) == 0