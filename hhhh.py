def diagonal_sum(matrix):
    n = len(matrix)
    primary_diag_sum = 0
    secondary_diag_sum = 0

    for i in range(n):
        primary_diag_sum += mat[i][i]
        if i != n - i - 1:
            secondary_diag_sum += mat[i][n - i - 1]
    total = primary_diag_sum + secondary_diag_sum
    return total


# mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# mat = [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]
mat = [[5]]
result = diagonal_sum(mat)

print(result)
