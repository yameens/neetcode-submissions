class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        result = []
        closed = 0
        opened = 0

        ## instead of creating every path and combination, only create valid ones you can have a more optimal approach

        ## count closed and open brackets, only add an open if it is less than n
        ## only add a closed if it is less than open

        

        def dfs(parent): 
            nonlocal opened, closed
            
            if len(parent) == (n * 2) and opened == n and closed == n: 
                result.append(parent)
                return
            
            if opened < n: 
                opened += 1
                parent += "("
                dfs(parent)

                parent = parent[:-1]
                opened -= 1
            
            if closed < opened:
                closed += 1 
                parent += ")"
                dfs(parent)

                parent = parent[:-1]
                closed -= 1


        dfs("")
        return result

            