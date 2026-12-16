class Solution:
    def maxArea(self, heights: List[int]) -> int:

        right = len(heights) - 1

        left = 0

        max_area = 0

      

        while right > left:

            curr_height = min(heights[left], heights[right])

            curr_length = right - left

            area = curr_height * curr_length

            if area > max_area:
                max_area = area

            if heights[left] < heights[right]:
                left += 1

            else:
                right -= 1

        return max_area