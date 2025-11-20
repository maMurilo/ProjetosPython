import rasterio
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

# Abrir o arquivo GeoTIFF exportado
with rasterio.open(r"C:\Users\Win11\Downloads\FBLA.tif") as src:
    # Ler as 3 bandas (RGB)
    red = src.read(1)
    green = src.read(2)
    blue = src.read(3)

    # Empacotar as bandas RGB
    rgb_image = np.stack((red, green, blue), axis=-1)

    # Exibir a imagem
    plt.imshow(rgb_image)
    plt.axis('off')  # Desativa os eixos

    # Salvar como PNG
    plt.savefig('output_image.png', bbox_inches='tight', pad_inches=0, dpi=300)
    plt.close()  # Fecha o plot após salvar
