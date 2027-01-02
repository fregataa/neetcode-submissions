class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1

        while l<r:
            if nums[l] == target:
                return l
            if nums[r] == target:
                return r
            mid = (l+r)//2
            if nums[mid] == target:
                return mid
            if nums[l] < nums[mid] < nums[r]:
                if nums[mid] < target:
                    l = mid+1
                elif nums[mid] > target:
                    r = mid
                else:
                    return mid
            elif nums[mid] < nums[r] < nums[l]:
                if target < nums[mid]:
                    r = mid
                elif nums[mid] < target < nums[r]:
                    l = mid + 1
                elif nums[r] < target < nums[l]:
                    return -1
                else:
                    r = mid
            else:
                if target < nums[r]:
                    l = mid+1
                elif nums[r] < target < nums[l]:
                    return -1
                elif nums[l] < target < nums[mid]:
                    r = mid
                else:
                    l = mid+1
        return l if l < len(nums) and nums[l] == target else -1