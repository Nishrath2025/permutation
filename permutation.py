class Solution:
    def permute(self, nums):
        result = []
        visited = [False] * len(nums)

        def backtrack(path):
            if len(path) == len(nums):
                result.append(path[:])
                return
            for i in range(len(nums)):
                if not visited[i]:
                    visited[i] = True
                    path.append(nums[i])
                    backtrack(path)
                    path.pop()
                    visited[i] = False
        
        backtrack([])
        return result

# Example usage:
sol = Solution()
print(sol.permute([1, 2, 3]))
