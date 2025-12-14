import numpy as np
from numpy.linalg import norm

class KMeans:
    def __init__(self, n_clusters=3, max_iter=100, random_state=42):
        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.random_state = random_state

    def initialize_centroids(self, X):
        np.random.seed(self.random_state)
        idx = np.random.permutation(X.shape[0])
        return X[idx[:self.n_clusters]]

    def compute_distance(self, X, centroids):
        dist = np.zeros((X.shape[0], self.n_clusters))
        for k in range(self.n_clusters):
            dist[:, k] = norm(X - centroids[k], axis=1) ** 2
        return dist

    def fit(self, X):
        self.centroids = self.initialize_centroids(X)

        for _ in range(self.max_iter):
            dist = self.compute_distance(X, self.centroids)
            self.labels = np.argmin(dist, axis=1)
            new_centroids = np.array([
                X[self.labels == k].mean(axis=0)
                for k in range(self.n_clusters)
            ])
            if np.all(self.centroids == new_centroids):
                break
            self.centroids = new_centroids

        return self.labels
