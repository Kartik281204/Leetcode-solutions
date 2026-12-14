class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        # nums1 = nums[:n]
        # nums2 = nums[n:]
        # nums3 = []
        # for i in range(n):
        #     nums3.append(nums1[i])
        #     nums3.append(nums2[i])
        # return nums3
        result = [] 
        for i in range(n):
            result.append(nums[i])
            result.append(nums[i+n])

        return result 