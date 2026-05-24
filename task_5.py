from collections import deque

from task_4 import Node, draw_tree


def build_example_tree():
    root = Node(0)
    root.left = Node(4)
    root.right = Node(1)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right.left = Node(3)
    root.right.right = Node(2)
    return root


def make_color(step, total):
    if total <= 1:
        value = 230
    else:
        value = 70 + int(160 * step / (total - 1))

    return f"#{value:02x}{value:02x}ff"


def count_nodes(root):
    if root is None:
        return 0

    count = 0
    stack = [root]

    while stack:
        node = stack.pop()
        count += 1

        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)

    return count


def dfs(root):
    result = []
    stack = [root]

    while stack:
        node = stack.pop()
        result.append(node)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return result


def bfs(root):
    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        result.append(node)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return result


def color_tree(root, traversal):
    total = count_nodes(root)

    for index, node in enumerate(traversal(root)):
        node.color = make_color(index, total)


if __name__ == "__main__":
    dfs_tree = build_example_tree()
    color_tree(dfs_tree, dfs)
    dfs_path = draw_tree(dfs_tree, "outputs/task_5_dfs.png")

    bfs_tree = build_example_tree()
    color_tree(bfs_tree, bfs)
    bfs_path = draw_tree(bfs_tree, "outputs/task_5_bfs.png")

    print(f"DFS збережено у файл: {dfs_path}")
    print(f"BFS збережено у файл: {bfs_path}")

