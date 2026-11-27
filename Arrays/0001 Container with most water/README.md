LeetCode Problem: 11

Difficulty: Medium

Topic: Array, Two Pointers, Greedy

Language: Python

Problem Statement

Given an integer array height of length n, there are n vertical lines. The endpoints of the i-th line are (i, 0) and (i, height[i]).

Find two lines that, together with the x-axis, form a container that holds the maximum amount of water.

Return the maximum amount of water the container can store.

Example

Input:

python
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]


Output:

python
49


Explanation:

Choose two lines:

Left index = 1, height = 8
Right index = 8, height = 7

Width = 8 - 1 = 7

Minimum height = min(8, 7) = 7

Area = Width × Minimum Height

Area = 7 × 7 = 49

Therefore, the maximum water that can be stored is 49.

Approach: Two Pointers

We use two pointers to solve this problem efficiently.

Initialize left at the first index.
Initialize right at the last index.
Calculate the width between the two pointers.
Find the minimum height between the two lines.
Calculate the area.
Update the maximum area.
Move the pointer with the smaller height.
Repeat until left and right meet.
Formula
python
width = right - left

min_height = min(height[left], height[right])

area = width * min_height

Python Solution
python
class Solution:
    def maxArea(self, height: List[int]) -> int:

        left = 0
        right = len(height) - 1

        max_water = 0

        while left < right:

            width = right - left

            min_height = min(height[left], height[right])

            area = width * min_height

            max_water = max(max_water, area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_water

Why Two Pointers?

The shorter line determines the water level.

If we move the taller line, the width decreases while the shorter line still limits the height.

Therefore, we move the shorter line because there is a possibility of finding a taller line and increasing the area.

Dry Run

Input:

python
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]

Left	Right	Width	Area	Max Water
0	8	8	8	8
1	8	7	49	49
1	7	6	18	49
1	6	5	35	49
1	5	4	16	49

The algorithm continues until both pointers meet.

Final Output:

python
49

Complexity Analysis

Time Complexity: O(n)

Both pointers move toward each other. Each element is visited at most once.

Space Complexity: O(1)

We use only a few variables and do not create any additional data structures.

Key Concepts Learned
Two Pointers
Greedy Algorithm
Array Traversal
Maximum Area Calculation
Python min() and max()
Important Takeaways
Width = right - left
Height = min(height[left], height[right])
Area = width * min_height
Always move the pointer with the smaller height.

Remember: The shorter wall limits the amount of water the container can hold.