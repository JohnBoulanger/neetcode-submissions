class Solution:
    def isValid(self, s: str) -> bool:
        pair = {")": "(", "}": "{", "]": "["}
        stack = []
        for c in s:
            # adding close bracket, make sure it has its pair
            if stack and c in pair:
                # end of stack is not the matching open bracked
                if stack[-1] != pair[c]:
                    return False
                # remove open bracket
                stack.pop()
            # otherwise add open bracket
            else:
                stack.append(c)

        return len(stack) == 0