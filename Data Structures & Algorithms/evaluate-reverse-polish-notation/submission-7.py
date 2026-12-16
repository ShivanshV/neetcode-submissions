class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token.isdigit() or (token[0] == "-" and token[1:].isdigit()):

              
                stack.append(int(token))
            else:
              
                second = stack.pop()
                first = stack.pop()

                if token == "+":
                  
                    stack.append(first+second)
                
                elif token == "-":
                  
                    stack.append(first-second)
                
                elif token == "/":
             
                    stack.append(int(first/second))
                
                elif token == "*":
                    print("hl")
                    stack.append(first*second)
        
        
        return stack[0]
