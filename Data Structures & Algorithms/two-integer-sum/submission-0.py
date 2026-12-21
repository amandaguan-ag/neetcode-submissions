# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         list_of_index=sorted((val, idx) for idx, val in enumerate(nums))
#         l,r= 0,len(nums)-1
#         while list_of_index[l][0]+list_of_index[r][0] !=target:
#             if list_of_index[l][0]+list_of_index[r][0]>target:
#                 r-=1
#             elif list_of_index[l][0]+list_of_index[r][0]<target:
#                 l+=1
#         return [list_of_index[l][1],list_of_index[r][1]]
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map={}
        for idx, val in enumerate(nums):
            remaining=target-val
            if remaining in map:
                return [map[remaining],idx]
            map[val]=idx
            

