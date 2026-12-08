class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # We use stack to store decreasing values
        stack = []
        # We store both temp and index for easy access
        result = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            # If stack empty, add
            if not stack:
                stack.append((temp, i))
            else:
                # If last temp > current temp, add to stack
                while stack and stack[-1][0] < temp:
                    # Pop and add the date difference to result
                    item = stack.pop()
                    result[item[1]] = i - item[1]
                stack.append((temp, i)) 
        return result


