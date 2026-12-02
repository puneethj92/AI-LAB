def alpha_beta(node, alpha, beta, maximizing):
    if isinstance(node, int):
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                if i + 1 < len(node):
                    print("Pruned:", node[i+1:])
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, alpha, beta, True))
            beta = min(beta, value)

            if beta <= alpha:
                if i + 1 < len(node):
                    print("Pruned:", node[i+1:])
                break

        return value

tree = [
    [
        [[9, 10], [8, 9]],
        [[7, 8], [6, 7]]
    ],
    [
        [[1, 2], [0, 3]],
        [[4, 5], [2, 3]]
    ]
]

result = alpha_beta(tree, float('-inf'), float('inf'), True)

print("\nOptimal value of MAX node:", result)
