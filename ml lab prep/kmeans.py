import random
import math

print("K-Means Clustering")

def find_centroids(cluster):
    x = sum(i[0] for i in cluster)/len(cluster)
    y = sum(i[1] for i in cluster)/len(cluster)
    return (x,y)

def distances (centroid, point):
    return math.sqrt((centroid[0] - point[0])**2 + (centroid[1] - point[1])**2)
pts = ((1,2),(2,4), (4,5), (5,4), (5,6), (7,8))
k = 3

centroids= random.sample(pts,k)
clusters = [[] for i in range(k)]

for points in pts:
    distance = [distances(i,points) for i in centroids]
    index = distance.index(min(distance))
    clusters[index].append(points)

centroids = [find_centroids(cluster) for cluster in clusters]


