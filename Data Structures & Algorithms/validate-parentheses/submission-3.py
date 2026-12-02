class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        count = -1
        for i in s:
            try:
                if i == '(':
                    stack.append(0)
                    count += 1
                elif i == '{':
                    stack.append(1)
                    count += 1
                elif i == '[':
                    stack.append(2)
                    count += 1
                elif (i == ')' and stack[count] == 0) or (i == '}' and stack[count] == 1) or (i == ']' and stack[count] == 2):
                    stack.pop()
                    count -= 1
                else:
                    return False
            except:
                return False
        if len(s) != 1 and count == -1: return True
        else: return False