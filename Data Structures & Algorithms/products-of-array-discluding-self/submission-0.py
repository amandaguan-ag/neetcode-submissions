# import math

# class Solution:
#     def productExceptSelf(self, nums: List[int]) -> List[int]:
#         total_product=math.prod(nums)
#         if total_product==0:
#             if nums.count(0)==1:
#                 index=nums.index(0)
                
#         else:
#             return [total_product // num for num in nums]

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        reverse_product = [1] * (n+1)
        for i in range(n - 1, -1, -1):
            reverse_product[i] = nums[i] * reverse_product[i + 1]
        res=[]
        prefix_product = 1
        for i, num in enumerate(nums):
            res.append(prefix_product * reverse_product[i + 1])
            prefix_product*=nums[i]
        return res