# Coding of a PSF simple simulator
Author: Nestor Espinoza (nespinoza@stsci.edu)

This piece of code has a simple PSF generator for a given exit pupil, motivated by trying to reproduce some figures in Figure 4 in [Makidon et al. (2007)](https://www.stsci.edu/files/live/sites/www/files/home/jwst/documentation/technical-documents/_documents/JWST-STScI-001157.pdf). Nothing too fancy about it other than performing a 2D Fourier Transform to calculate the Fresnel-Kirchhoff diffraction integral (in the Fraunhofer approximation) for a given exit pupil painted with zeros and ones.

## Usage

The `plot_psf.py` function is the one that generates the plot. The default is a hexagon (Figure 4b in the report listed above). Run the function and you will get an image of the exit pupil and the corresponding PSF.

You can simply modify the exit pupil in that function by any that you want to implement in the `exit_pupils.py` script (right now there's a simple circular one, a "slit" (see below) and the hexagon --- in theory you can paint anything you want and the code will generate back the PSF).

## Details

The main calculation is a simple function coded up in the `utils.py` file. The diameter (6.5 m) and wavelengths (2 microns) used there are the ones corresponding to JWST. The `oversampling` was chosen by hand by tweaking it until the airy rings in the circular aperture looked relatively free of numerical artifacts. The output of the main function (the Fresnel-Kirchhoff diffraction integral, `fk_integral`) returns the coordinates in the image plane in milliarcseconds, `u` and `v`, of the diffraction integral for the electric field in the image plane `psi(u, v)`.

## Acknowledgments

This function was coded up after a discussion with Mairan Teodoro at STScI noted that in Figure 4 of the report the PSF of the hexagon appears rotated. As they correctly pointed out, the PSF spikes should match the sides of the hexagon, not the corners. This is exactly what is shown in the `plot_psf.py` plot.`

### But why?

Oh, why the diffraction spikes should be perpendicular to the edges? The 1D intuition is that a constant function's Fourier Transform is the Dirac Delta's at 0. Changing that constant "draws" a line perpendicular to the constant function in the Fourier domain. In 2D, a very similar thing happens. 

The easiest way to see this is to imagine an exit pupil that is simply a slit of width `a`. The Transform is constant along the direction of the slit, and has a finite width in the direction perpendicular to it. The Fresnel-Kirchhoff diffraction integral gives in that case a delta function multiplied by a sinc (and constants), which is perpendicular to the slit direction. This is the slit pupil coded up in `exit_pupil.py`.

## AI usage statement

NE coded an initial version of this script. A quicker and more elegant version of that using only `Numpy` was suggested by ChatGPT's online chatbot using the GPT-6.3 Astra model. That is the version that is implemented here in `utils.py`; the model also assisted on coding up the hexagon and slit models. NE reviewed the resulting code and is responsible for its implementation and scientific interpretation.
