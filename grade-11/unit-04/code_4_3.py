# Code 4.3: find the fruit in a picture made of numbers
import numpy as np

picture = np.array([[210, 205, 208, 212, 209, 207],
                    [206, 211, 120, 118, 125, 204],
                    [209, 207, 122,  40, 119, 210],
                    [204, 208, 117, 121, 116, 206],
                    [211, 208, 206, 209, 205, 212]])

fruit = picture < 160
spots = picture < 60
rows, cols = np.nonzero(fruit)
print("Fruit pixels:", fruit.sum())
print("Dark-spot pixels:", spots.sum())
print("Pick point: row", rows.mean(), "column", cols.mean())
