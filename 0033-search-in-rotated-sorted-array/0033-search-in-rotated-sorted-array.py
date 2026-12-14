class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lb=0
        ub=len(nums)-1
        while lb<=ub:
            mid=(lb+ub)//2
            if nums[mid]==target:
                return mid
            if nums[mid]<=nums[ub]:
                if nums[mid]<target<=nums[ub]:
                    lb=mid+1
                else:
                    ub=mid-1
            else:
                if nums[lb]<=target<nums[mid]:
                    ub=mid-1
                else:
                    lb=mid+1
        return -1
    

# class Solution:
#     def search(self, nums: List[int], target: int) -> int:
#         first = 0
#         last = len(nums) - 1

#         while(first <= last):
#             mid = first + (last - first) // 2
#             if(nums[first] <= nums[mid] and nums[mid] > nums[last]):
#                 first = mid + 1
#             elif(nums[mid] <= nums[last] and nums[first] > nums[mid]):
#                 first += 1
#             else:
#                 break

#         if(target > nums[last]):
#             last = first - 1
#             first = 0

#         while(first <= last):
#             mid = first + (last - first) // 2

#             if(target > nums[mid]):
#                 first = mid + 1
#             elif(target < nums[mid]):
#                 last = mid - 1
#             else:
#                 return mid
        
#         return -1