class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        result = []
        closed = 0
        opened = 0

        def dfs(parent): 
            
            if len(parent) == (n * 2): 
                stack = []
                for item in parent: 
                    if item == "(":
                        stack.append(item)

                    if item == ")":
                        if not stack:
                            return

                        late = stack.pop()
                        if late != "(":
                            return
                if not stack: 
                    result.append(parent)
                    
                return
            
            if len(parent) > n * 2: 
                return
            
            parent += "("
            dfs(parent)

            parent = parent[:-1]
            parent += ")"
            dfs(parent)

        dfs("")
        return result

            