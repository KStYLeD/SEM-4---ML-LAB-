import math
import random
print("K-Medoid Algorithm")

def distance(point,medoid):
    return math.sqrt((point[0] - medoid[0])**2 + (point[1] - medoid[1])**2)

def assign_clusters(pts, medoids):
    clusters = [[] for i in range(k)]
    for i in pts:
        distances = []
        for j in medoids:
            distances.append(distance(i,j))
        clusters[distances.index((min(distances)))].append(i)
        
    return clusters

def cost_calc(medoids, clusters):
    cost = 0
    for i in clusters:
        for j in i:
            cost += distance(j,medoids[clusters.index(i)])
    return cost

def update_medoid(clusters):
    new_medoid = []
    for cluster in clusters:
        cost = []
        for candidate in cluster:
            costs = 0
            for i in cluster:
                costs+= distance(i, candidate)
            cost.append(costs)
        
        index = cost.index(min(cost))
        new_medoid.append(cluster[index])
    return new_medoid
    
pts = ((1,2),(2,4), (4,5), (5,4), (5,6), (7,8))
k = 3


medoids = random.sample(pts,k)
iteration = 0
while True:
    iteration += 1
    # Step 2: Assign points to clusters
    clusters = assign_clusters(pts, medoids)
    
    # Step 3: Update medoids
    new_medoids = update_medoid(clusters)
    
    # Step 4: Check for convergence
    if new_medoids == medoids:
        break
    
    medoids = new_medoids



