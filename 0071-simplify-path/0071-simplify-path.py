class Solution:
    def simplifyPath(self, path: str) -> str:
        stack: list[str] = []

        for token in path.split("/"):
            if not token or token == ".":
                # Ignore redundant slashes ("//") and current-directory markers (".").
                continue
            if token == "..":
                # Backtrack to parent directory if not already at root.
                if stack:
                    stack.pop()
            else:
                # Push valid directory/file name onto the traversal stack.
                stack.append(token)

        return "/" + "/".join(stack)
        