class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []
        cur = []

        def dfs(start, remaining):
            if remaining == 0:
                result.append(cur.copy())
                return
            
            if remaining < 0:
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                cur.append(candidates[i])
                dfs(i + 1, remaining - candidates[i])
                cur.pop()


                
        dfs(0, target)
        return result
            
            
        