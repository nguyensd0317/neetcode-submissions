class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        for characters in s:
            if characters == ")":
                if stack:
                    char = stack.pop()
                    if char == "(":
                        continue
                return False
            elif characters == "}":
                if stack:
                    char = stack.pop()
                    if char == "{":
                        continue
                return False
            elif characters == "]":
                if stack:
                    char = stack.pop()
                    if char == "[":
                        continue
                return False

            
            else:
                stack.append(characters)
            
        
        return not stack

    
        