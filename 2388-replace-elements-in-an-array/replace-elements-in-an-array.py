class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        f = {}
        for i in range(0 , len(nums)):
            f[nums[i]] = i
        print(f)
        for i in range(0 , len(operations)):
            a = operations[i][0]
            if (a in f):
                nums[f[a]] = operations[i][1]
                b =  f[a]
                f[operations[i][1]] = b
                f.pop(a)
        print(nums)
        return nums