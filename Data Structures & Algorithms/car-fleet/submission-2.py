class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #s = d/t
        #time = (target - d)/speed

        combined = []
        for i in range(len(position)):
            combined.append((position[i],speed[i]))
        
        combined.sort()
        #print(combined)
        stack = []
        for position, speed in combined:
            time = (target-position)/speed

            while stack and stack[-1] <= time:
                stack.pop()
            
            stack.append(time)

        return len(stack)
