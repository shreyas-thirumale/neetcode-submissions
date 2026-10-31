class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        largest = 0
        for i in range(len(heights)):
            if len(stack) == 0:
                stack.append([i, heights[i]])
                continue
            else:
                index = i
                while len(stack) > 0 and heights[i] < stack[-1][1]:
                    element = stack.pop()
                    largest = max(largest, element[1] * (i-element[0]))
                    index = element[0]
                stack.append([index, heights[i]])
        while len(stack) > 0:
            largest = max(largest, stack[-1][1] * (len(heights) - stack.pop()[0]))
        return largest
                

        