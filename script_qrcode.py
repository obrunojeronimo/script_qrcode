import qrcode

# pip install qrcode[pil]

texto = "https://linkdeexemplo.com"  # conteúdo do QR, troque pelo seu link ou texto
arquivo_saida = "qrcode.png"  # define o nome do arquivo gerado

img = qrcode.make(texto)  # cria a imagem do QR
img.save(arquivo_saida)  # salva em PNG

print(
    f"QR code salvo em: {arquivo_saida}"
)  # apenas para confirmar a criação do arquivo, pode excluir se quiser
