class Solution:
    def lowerbound(self, nums, target):
        left = 0
        right = len(nums) - 1
        lb = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] >= target:
                lb = mid
                right = mid - 1
            else:
                left = mid + 1
        return lb#if list is empty
    def upperbound(self, nums, target):
        left = 0
        right = len(nums) - 1
        ub = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] <= target:
                ub = mid
                left = mid + 1
            else:
                right = mid - 1
        return ub

    def searchRange(self, nums: List[int], target: int) -> List[int]:
        f_oc = self.lowerbound(nums, target)
        l_oc = self.upperbound(nums, target)
        if f_oc ==-1 or nums[l_oc]!=target:# empty list or when target elemnet not found
            return [-1,-1]
        return [f_oc, l_oc]