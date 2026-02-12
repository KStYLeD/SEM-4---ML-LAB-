import math
print("LDA")

import math
print("LDA")

# ----- 2D Data with Labels -----
# [x, y, class]
data = [
    [2.5, 2.4, 0],
    [0.5, 0.7, 0],
    [2.2, 2.9, 0],
    [3.1, 3.0, 1],
    [2.3, 2.7, 1],
    [2.0, 1.6, 1]
]

# ----- Separate Classes -----
def separate_classes(data):
    class0 = []
    class1 = []
    for row in data:
        if row[2] == 0:
            class0.append([row[0], row[1]])
        else:
            class1.append([row[0], row[1]])
    return class0, class1


# ----- Mean Calculation -----
def mean_calc(data):
    x_sum = 0
    y_sum = 0
    for point in data:
        x_sum += point[0]
        y_sum += point[1]
    return (x_sum/len(data), y_sum/len(data))


# ----- Within-Class Scatter Matrix -----
def scatter_matrix(data, mean):
    scatter = [[0, 0], [0, 0]]
    for point in data:
        x = point[0] - mean[0]
        y = point[1] - mean[1]

        scatter[0][0] += x * x
        scatter[0][1] += x * y
        scatter[1][0] += y * x
        scatter[1][1] += y * y

    return scatter


# ----- 2x2 Matrix Inverse -----
def inverse2x2(mat):
    a, b = mat[0]
    c, d = mat[1]
    det = a*d - b*c
    return [[d/det, -b/det],
            [-c/det, a/det]]


# ----- Matrix-Vector Multiply -----
def mat_vec_mult(mat, vec):
    result = [0, 0]
    for i in range(2):
        for j in range(2):
            result[i] += mat[i][j] * vec[j]
    return result


# ----- Project Data -----
def project_data(data, w):
    projected = []
    for point in data:
        value = point[0]*w[0] + point[1]*w[1]
        projected.append(value)
    return projected


# ----- Main -----
class0, class1 = separate_classes(data)

mean0 = mean_calc(class0)
mean1 = mean_calc(class1)

S0 = scatter_matrix(class0, mean0)
S1 = scatter_matrix(class1, mean1)

# Within-class scatter
Sw = [
    [S0[0][0] + S1[0][0], S0[0][1] + S1[0][1]],
    [S0[1][0] + S1[1][0], S0[1][1] + S1[1][1]]
]

Sw_inv = inverse2x2(Sw)

# mean difference
mean_diff = [mean1[0] - mean0[0], mean1[1] - mean0[1]]

# Projection vector
w = mat_vec_mult(Sw_inv, mean_diff)

print("Projection Vector (w):", w)

# Project all data
all_points = [[row[0], row[1]] for row in data]
projected = project_data(all_points, w)

print("Projected Values:")
print(projected)
