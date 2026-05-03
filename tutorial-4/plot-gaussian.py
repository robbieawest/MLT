#!/usr/bin/env python3

import matplotlib
from matplotlib import pyplot

import numpy
import numpy.random
import math


def gauss(x, mean, A):
    return (1.0 / (math.pow(2.0 * math.pi, len(x) / 2.0) * math.pow(numpy.linalg.det(A), 0.5))
      * math.exp(-0.5 * (x - mean).T @ A @ (x - mean)))


x = [(i - 50) / 20 for i in range(0, 100)]
y = [(i - 50) / 20 for i in range(0, 100)]

mu = numpy.array([0, 0])
A = numpy.array([[1.25, -0.75], [-0.75, 1.25]])

x_mesh = []
y_mesh = []
z_mesh = []

for xi in x:
    xrow = []
    yrow = []
    zrow = []

    for yi in y:
        xrow.append(xi)
        yrow.append(yi)
        v = numpy.array([xi, yi])
        zrow.append(gauss(v, mu, A))

    x_mesh.append(xrow)
    y_mesh.append(yrow)
    z_mesh.append(zrow)

fig = pyplot.figure()
ax = fig.add_subplot(111)
ax.contour(x_mesh, y_mesh, z_mesh)
fig.savefig('gaussian.png', dpi=200, bbox_inches='tight')

