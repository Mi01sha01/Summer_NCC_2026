class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        nums = ""
        for i in digits:
            nums += str(i)
        #nums = "123" 
        nums = str(int(nums) + 1)
        li = []
        for j in nums:
            li.append(int(j))


        return li
