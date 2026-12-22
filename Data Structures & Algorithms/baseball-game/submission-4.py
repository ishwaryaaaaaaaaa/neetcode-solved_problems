class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for i in range(len(operations)):

            if operations[i].isdigit():
                stack.append(int(operations[i]))

            elif operations[i] == "C":
                stack.pop()

            elif operations[i] == "D":
                stack.append(stack[-1] * 2)

            else:  # "+"
                stack.append(stack[-1] + stack[-2])

        return sum(stack)

         



      