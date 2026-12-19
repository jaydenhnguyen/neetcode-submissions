"""
idea: for each column, calculate how much water we can put in.
 so as the given example: 
 - the col has index 2 can contain 2 water.
 - the col has index 5 can contain 3 water
 final result is the total sum of all water

how to calculate the water level for each col?

 height[2] has 2 water = min(height[1], height[3]) - height[2]
 height[4] has 2 water = min(height[3], height[7]) - height [4]
 height[5] has 3 water = min(height[3], height[7]) - height [5]
 height[6] has 2 water = min(height[3], height[7]) - height [6]
 ...

 => height[i] has x water = min(height[i]'s left side, height[i]'s right side) - height[i]

how to determine the left and right side of height[i]?

left side of heigh[5] and height[6] is height[3] -> why not height[i-1]?


"""

class Solution:
    def trap(self, height: List[int]) -> int:
        max_on_left_side = [0] * len(height)
        max_on_right_side = [0] * len(height)

        temp_left_max = 0
        for i in range(1, len(height)):
            temp_left_max = max(temp_left_max, height[i-1])
            max_on_left_side[i] = temp_left_max
        
        temp_right_max = 0
        for i in range (len(height)-2, -1, -1):
            temp_right_max = max(temp_right_max, height[i+1])
            max_on_right_side[i] = temp_right_max

        count = 0
        for i in range(len(height)):
            pivot = min(max_on_left_side[i], max_on_right_side[i])
            if pivot > height[i]:
                count += pivot - height[i]
        
        return count

            












        