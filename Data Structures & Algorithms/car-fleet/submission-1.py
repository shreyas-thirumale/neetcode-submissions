class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        arr = [[0] * 2 for _ in range(len(position))]
        for i in range(len(position)):
            arr[i][0] = position[i]
            arr[i][1] = speed[i]
        temp = sorted(arr, key = lambda x: (-x[0], x[1]))
        stack = []
        for pair in temp:
            dist = target - pair[0]
            sp = pair[1]
            if len(stack) == 0:
                stack.append(dist/sp)
            else:
                if stack[-1] < dist/sp:
                    stack.append(dist/sp)
        return len(stack)
        