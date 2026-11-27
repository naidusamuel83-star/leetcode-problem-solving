
def maxArea(height):

    left = 0
    right = len(height) - 1

    max_water = 0

    while left < right:

        # Calculate width
        width = right - left

        # Find the shorter wall
        min_height = min(height[left], height[right])

        # Calculate water area
        area = width * min_height

        # Update maximum water
        max_water = max(max_water, area)

        # Move the pointer with smaller height
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water


# Driver Code
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]

result = maxArea(height)

print("Maximum Water:", result)
