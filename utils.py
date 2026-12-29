import numpy as np

def fk_integral(A, D=6.5, wavelength=2e-6, oversampling=8, C=1):

    A = np.asarray(A)
    ny, nx = A.shape

    dx = D / nx

    pad_x = (oversampling - 1) * nx
    pad_y = (oversampling - 1) * ny

    A_padded = np.pad(
        A,
        ((pad_y // 2, pad_y - pad_y // 2),
         (pad_x // 2, pad_x - pad_x // 2)),
        mode='constant'
    )

    psi = C * dx**2 * np.fft.fftshift(
        np.fft.fft2(np.fft.ifftshift(A_padded))
    )

    u = wavelength * np.fft.fftshift(
        np.fft.fftfreq(A_padded.shape[1], d=dx)
    )

    v = wavelength * np.fft.fftshift(
        np.fft.fftfreq(A_padded.shape[0], d=dx)
    )

    rad_to_mas = 180 / np.pi * 3600 * 1000

    return u * rad_to_mas, v * rad_to_mas, psi
