#!/usr/bin/env python3

import matplotlib
from matplotlib import pyplot

import numpy
import numpy.random
import math


mu = numpy.array([0, 0])
A = numpy.array([[1.25, -0.75], [-0.75, 1.25]])

S = numpy.linalg.inv(A)

gen = numpy.random.default_rng()
samples = gen.multivariate_normal(mu, S, 1000)

x, y = samples.T

U, Si, V = numpy.linalg.svd(samples / math.sqrt(1000))
print(Si)

fig = pyplot.figure()
ax = fig.add_subplot(111)
ax.plot(x, y, 'o')
ax.plot([0, V[0][0] * Si[0] ** 2], [0, V[0][1] * Si[0] ** 2], '-', linewidth=4)
ax.plot([0, V[1][0] * Si[1] ** 2], [0, V[1][1] * Si[1] ** 2], '-', linewidth=4)
fig.savefig('gaussian-samples.png', dpi=200, bbox_inches='tight')

