import numpy as np
from matplotlib.colors import LogNorm
import matplotlib.pyplot as plt
import exit_pupils, utils

image = exit_pupils.hexagonal(size = 1024)
im = plt.imshow( image )

plt.show()

u, v, fk = utils.fk_integral(image)

PSF = np.abs(fk)**2

PSF = PSF / np.max(PSF)

im = plt.imshow( PSF, 
                 interpolation = 'none',
                 norm = LogNorm(vmin=1e-7, vmax=1e-3)
     )

#plt.xlim(int(len(u)*0.5) - 250, int(len(u)*0.5) + 250)
#plt.ylim(int(len(u)*0.5) - 250, int(len(u)*0.5) + 250)

plt.show()
