# approach 
    # use binary search instead of simple, linear search bcause array is already sorted and time complexity must be O(log n)
    # in binary search, array is halved iteratively 

# data structures - array 
# time complexity 
# edge cases 

# result: index or -1

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums)-1

        while(low <= high):
            middle = (low + high)//2 

            if (nums[middle] == target):
                return middle
                
            elif (nums[middle] < target):
                low = middle + 1 # to go left of the index
            elif (nums[middle] > target):
                high = middle - 1 # to go right of the index
        else:
            return -1 
        

