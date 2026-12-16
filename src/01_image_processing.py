import cv2

# Carregar a imagem
imagem = cv2.imread("images/trajeto.jpg")

# Converter para escala de cinza
cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

# Salvar a imagem processada
cv2.imwrite("results/trajeto_cinza.jpg", cinza)

print("Processamento concluído!")
# Binarizar a imagem
_, binaria = cv2.threshold(cinza, 180, 255, cv2.THRESH_BINARY)

# Salvar o resultado
cv2.imwrite("results/trajeto_binario.png", binaria)

print("Binarizacao concluida!")
# Detectar bordas
bordas = cv2.Canny(binaria, 50, 150)

# Salvar a imagem
cv2.imwrite("results/trajeto_bordas.png", bordas)

print("Deteccao de bordas concluida!")
