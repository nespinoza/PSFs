import numpy as np

def circular(size = 1024):

    img = np.zeros([ size, size ])
    coordinates = np.dstack( np.meshgrid(np.arange(size), 
                                         np.arange(size), 
                                         indexing = 'ij') 
                           )

    center = ( size - 1 )/ 2.0
    radius = size / 2.0

    dist_sq = np.sum( (coordinates - center) ** 2, axis=-1 )

    img[dist_sq < radius ** 2] = 1

    return img

def hexagonal(size=1024):

    img = np.zeros([size, size])

    x, y = np.meshgrid(np.arange(size),
                       np.arange(size))

    center = (size - 1) / 2.0
    radius = size / 2.0

    x = np.abs(x - center)
    y = np.abs(y - center)

    vertical_sides = x < np.sqrt(3) * radius / 2
    inclined_sides = y + x / np.sqrt(3) < radius

    img[vertical_sides & inclined_sides] = 1

    return img

def slit(size=1024, a = 100):

    img = np.zeros([size, size])

    if size % 2 == 0:

        center = int( size / 2 )

    else:

        center = int( ( size - 1 ) / 2 )

    img[  center - a : center + a + 1 ] = 1

    return img
