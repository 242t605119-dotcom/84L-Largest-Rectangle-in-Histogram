class Solution:
    def largestRectangleArea(self, heights):
        stack = []
        max_area = 0

        for i, height in enumerate(heights):
            start = i

            while stack and stack[-1][1] > height:
                index, h = stack.pop()
                max_area = max(max_area, h * (i - index))
                start = index

            stack.append((start, height))

        for i, height in stack:
            max_area = max(max_area, height * (len(heights) - i))

        return max_area
