import math
print("PCA")

data = [
    [2.5, 2.4],
    [0.5, 0.7],
    [2.2, 2.9],
    [1.9, 2.2],
    [3.1, 3.0],
    [2.3, 2.7],
    [2.0, 1.6],
    [1.0, 1.1],
    [1.5, 1.6],
    [1.1, 0.9]
]

def mean_calc(data):
    x = sum([i[0] for i in data])
    y = sum([i[1] for i in data])
    meanx = x / len(data)
    meany = y / len(data)
    return (meanx,meany)


def cov_matrix(data, mean):
    m = len(data[0])
    cov = [[0] * m for i in range(m)]
    for i in range(m):
        for j in range(m):
            cov[i][j] = sum((data[k][i] - mean[i]) * (data[k][j] - mean[j]) for k in range(n)) / (n-1)
    return cov

def eigen2x2(cov_matrix):
    a, b = cov_matrix[0]
    c, d = cov_matrix[1]

    trace = a + d
    det = a*d - c*b
    l1 = trace/2 + math.sqrt((trace/2)**2 - det)
    l2 = trace/2 - math.sqrt((trace/2)** 2 - det)
    
    if (b!=0):
        v1 = [l1-d, b]
        v2 = [l2-d, b]
    elif (c!=0):
        v1 = [c, l1- a]
        v2 = [c, l2 - a]
    else:
        v1 = [1, 0]
        v2 = [0, 1]
    
    v1 = [x/math.sqrt(v1[0]**2 + v1[1]**2) for x in v1]
    v2 = [x/math.sqrt(v2[0]**2 + v2[1]**2) for x in v2]
    return [(l1,v1),(l2,v2)]

def project_data(data, eigen):
    project_data = []
    for pts in data:
        proj = sum(pts[i] * eigen[i] for i in range(len(eigen)))
        project_data.append(proj)
    return project_data
            
    
n = len(data)
m = len(data[0])

mean = mean_calc(data)
cov = cov_matrix(data,mean)
eig = eigen2x2(cov)
eig.sort(key = lambda x : x[0], reverse=True)
pc1 = eig[0][1]
projected = project_data(data,pc1)

print(projected)
