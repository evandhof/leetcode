# trick here is to build up the path as you go and keep it alongside nodes as part 
# of the stack element (node, "1->2")


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        if root is None:
            return []

        # iterative
        stack = deque() 
        res = []

        stack.append((root, f"{root.val}"))
        while len(stack) != 0:
            curr, curr_path = stack.pop()
            if curr.left is not None:
                stack.append((curr.left, curr_path + f"->{curr.left.val}"))
            if curr.right is not None:
                stack.append((curr.right, curr_path + f"->{curr.right.val}"))
            if curr.left is None and curr.right is None:
                res.append(curr_path)
        
        return res

        # recursive
        # path = deque()
        # res = []
        # self.recursive(root, path, res)
        # return res

    # def recursive(self, curr, path, res):
    #     path.append(str(curr.val))

    #     if curr.left is None and curr.right is None:
    #         res.append("->".join(path))
    #         path.pop()
    #         return

    #     if curr.left is not None:
    #         self.recursive(curr.left, path, res)

    #     if curr.right is not None:
    #         self.recursive(curr.right, path, res)

    #     path.pop()
    #     return

        
