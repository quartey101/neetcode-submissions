class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        index1 = 0
        index2 = len(numbers) - 1

        while index1 < index2:
            ans = numbers[index1] + numbers[index2]
            if ans > target:
                index2 -= 1
            elif ans < target:
                index1 += 1
            elif ans == target:
                return [index1 + 1 , index2 + 1]
