# approach

    # algo - binary search 
    # why - problem is simple search as time and space complexity of O(n). you must go through the list index by index. binary search halves the array through each iteration, so reduces time spent searching for the element you need. 

# data structure - arrays (lists in python)
# edge cases 
# time and space complexity 

## known: nums array, already sorted, integer target
## result: index or -1

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums)-1

        while(low <= high):
            middle = (low + high)//2

            if(nums[middle] == target):
                 return middle
            
            elif(nums[middle] < target):
                low = middle + 1

            elif(nums[middle] > target):
                high = middle - 1
        
        else:
            return -1
            
        


