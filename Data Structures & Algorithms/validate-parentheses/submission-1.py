class Solution:
    def isValid(self, s: str) -> bool:
        valid_p = {"[": "]", "{" : "}", "(": ")"}
        closing_p = {"}": "{", "]" : "[", ")" : "("}
        stack = []
        for i in s:
            print(i)
            print("The stack", stack)
            if i in valid_p.keys():
                stack.append(i)
                print("Adding to the stack")
            if i in closing_p.keys():
                if len(stack) != 0 and closing_p[i] == stack[-1]:
                    stack.pop()
                    print("Removing from the stack")
                else: 
                    return False
        return len(stack) == 0 