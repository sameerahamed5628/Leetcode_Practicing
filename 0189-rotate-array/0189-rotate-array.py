class Solution(object):
    def rotate(self, nums, k):
        n=len(nums)
        k=k%n
        def rotated(left,right):
            while left<right:
                nums[left],nums[right]=nums[right],nums[left]
                left+=1
                right-=1
        
        rotated(0,n-1)
        rotated(0,k-1)
        rotated(k,n-1)
        
        
        
    