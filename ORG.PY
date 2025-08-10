import os
import shutil

    
    # definindo a variavel rota para ser organizada

origin_folder = r"C:\Users\igbal\OneDrive\Área de Trabalho\testepy"

    # variavel dicionario
categories ={
    'imagem':['.jpg' , '.png' ],
    'documents':['.pdf' , '.xml' ],
    'istall':['.exe' ]
}


# criação das pastas
for category in categories:
 destiny_caminho = os.path.join(origin_folder,category)
 os.makedirs(destiny_caminho,exist_ok = True )


# pecorre os arquivos na pasta de origem e verifica se é uma pasta ou arquivo(= pasta => continua)
for files in os.listdir(origin_folder):
  file_caminho = os.path.join(origin_folder,files)

  if os.path.isdir(file_caminho):
     continue
  
  _,extension = os.path.splitext(files)

  for category, extensions in categories.items():
   if extension.lower() in extensions:  # Verifica se a extensão é válida
     destiny = os.path.join(origin_folder, category, files)
     shutil.move(file_caminho, destiny)
     print(f"Movido: {files} -> {category}")
     break
     
   