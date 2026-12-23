class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numbers = []
        operations = {"+", "*", "-", "/"}
        dummy = 0
        
        for values in tokens:
            if values in operations:
                if len(numbers) > 1:
                    num2 = int(numbers.pop())
                    num1 = int(numbers.pop())
                if values == "+":
                    dummy = num1 + num2
                elif values == "/":
                    dummy = num1 / num2
                elif values == "*":
                    dummy = num1 * num2
                elif values == "-":
                    dummy = num1 - num2
                numbers.append(dummy)
            else:
                numbers.append(values)
        return(int(numbers[0]))

                

