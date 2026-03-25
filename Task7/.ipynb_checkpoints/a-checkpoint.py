import numpy as np
from astropy.io import fits
import matplotlib.pyplot as plt
import os

path = "/net/dataserver3/data/users/sterrenwacht/images/210418/STL-6303E/i/"
files = [f for f in os.listdir(path) if f.endswith('.fits')]
files.sort()

images = [fits.getdata(os.path.join(path, f)) for f in files]

stack_raw = np.mean(images, axis=0)

ref = images[0]
aligned = [ref]

for img in images[1:]:
    shift_y, shift_x = np.unravel_index(np.argmax(np.fft.ifft2(np.fft.fft2(ref) * np.fft.fft2(img).conj()).real), ref.shape)
    shift_y = shift_y if shift_y < ref.shape[0]//2 else shift_y - ref.shape[0]
    shift_x = shift_x if shift_x < ref.shape[1]//2 else shift_x - ref.shape[1]
    aligned_img = np.roll(img, shift=(shift_y, shift_x), axis=(0,1))
    aligned.append(aligned_img)

stack_aligned = np.mean(aligned, axis=0)

plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.title("Stack without alignment")
plt.imshow(stack_raw, cmap='gray')
plt.colorbar()

plt.subplot(1,2,2)
plt.title("Stack with alignment")
plt.imshow(stack_aligned, cmap='gray')
plt.colorbar()

plt.show()