

def alphabeta(node, depth, alpha, beta, maximizing):
    if isinstance(node, int):
        return node, [node]

    if maximizing:
        value = float('-inf')
        best_path = []

        for child in node:
            v, path = alphabeta(child, depth + 1, alpha, beta, False)

            if v > value:
                value = v
                best_path = [value] + path

            alpha = max(alpha, value)

            if beta <= alpha:
                print("Pruned:", node[node.index(child) + 1:])
                break

        return value, best_path

    else:
        value = float('inf')
        best_path = []

        for child in node:
            v, path = alphabeta(child, depth + 1, alpha, beta, True)

            if v < value:
                value = v
                best_path = [value] + path

            beta = min(beta, value)

            if beta <= alpha:
                print("Pruned:", node[node.index(child) + 1:])
                break

        return value, best_path


# Game tree
tree = [
    [3, 5],
    [6, 9],
    [1, 2]
]

value, path = alphabeta(tree, 0, float('-inf'), float('inf'), True)

print("\nRoot Node Value:", value)
print("Optimal Path:", path)

output

Pruned: [2]

Root Node Value: 6
Optimal Path: [6, 6, 6]
