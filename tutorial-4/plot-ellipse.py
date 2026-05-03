#!/usr/bin/env python3

import matplotlib
from matplotlib import pyplot

import numpy
import math

x = [(i - 50) / 20 for i in range(0, 100)]
y = [(i - 50) / 20 for i in range(0, 100)]

A = [[0.5, 0], [0, 2]]

points = []

for xi in x:
    for yi in y:
        v = numpy.array([xi, yi])
        c = v.T @ A @ v

        if c <= 1:
            points.append(v)


fig = pyplot.figure()
ax = fig.add_subplot(111)
ax.set_xlim([-3, 3])
ax.set_ylim([-3, 3])
ax.plot([t[0] for t in points], [t[1] for t in points], 'o')
fig.savefig('ellipse.png', dpi=200, bbox_inches='tight')
