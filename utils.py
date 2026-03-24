from math import *
from turtle import *
from random import *
from typing import TextIO

class SolveHelper27:
    """
        class for help with boilerplate code blocks from 27 ege task 
        realize with @staticmethod

        Use case:
        fileA = open('27A.txt')
        fileB = open('27B.txt')

        dotsA = SolveHelper27.get_points_from_file(fileA)
        dotsB = SolveHelper27.get_points_from_file(fileB)

        #Кластеризация
        clustersA = SolveHelper27.db_scan(dotsA)
        clustersB = SolveHelper27.db_scan(dotsB)

        centroidsA = SolveHelper27.find_centroids(clustersA)
        centroidsB = SolveHelper27.find_centroids(clustersB)
    """

    @staticmethod 
    def get_points_from_file(file: TextIO):
        try:
            return [list(map(float, s.replace(',', '.').split())) for s in file]
        except:
            file.seek(0)
            file.readline()
            return [list(map(float, s.replace(',', '.').split())) for s in file]


    @staticmethod
    def view_data(data, m=15, size_dot=5, color='red'):
        tracer(0)
        up()
        for x, y in data:
            goto(x*m, y*m)
            dot(size_dot, color)
        done()

    @staticmethod
    def db_scan(data, radius: int = 5, fake = None | int):
        clusters = []

        while data:
            cl = [data.pop(0)]
            for p in cl:
                sosedi = [p1 for p1 in data if dist(p1, p) < radius]
                for s in sosedi:
                    cl.append(s)
                    data.remove(s)
            if fake:
                if len(cl) > 1:
                    clusters.append(cl)
            else:
                clusters.append(cl)
        print(f'Кол-во кластеров: {len(clusters)}')
        print(f'Длинны кластеров: {[len(cl) for cl in clusters]}')
        return clusters

    @staticmethod
    def draw_clusters(clusters: list, m: int = 15, dot_size = 5):
        up()
        tracer(0)
        for cl in clusters:
            color = (
                random(),
                random(),
                random(),
            )
            for p in cl:
                goto(p[0]*m, p[1]*m)
                dot(dot_size, color)
        done()
    
    @staticmethod
    def find_centroid(cluster: list):
        res = []
        for p1 in cluster:
            ls = 0
            for p2 in cluster:
                ls += dist(p1, p2)
            res.append([ls, p1])

        return min(res)[1]
    
    @classmethod
    def find_cenroids(cls, clusters):
        return [cls.find_centroid(cl) for cl in clusters]
    
    @staticmethod
    def find_anti_centroid(cluster: list):
        res = []
        for p1 in cluster:
            ls = 0
            for p2 in cluster:
                ls += dist(p1, p2)
            res.append([ls, p1])

        return max(res)[1]


