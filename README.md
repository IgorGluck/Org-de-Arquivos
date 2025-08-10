# 📂 Org-de-Arquivos - Organizador Automático de Arquivos

**Um script Python inteligente para organizar seus arquivos automaticamente por categorias**

## ✨ Funcionalidades Principais

✅ Organização automática por tipo de arquivo  
✅ Sistema de categorias totalmente configurável  
✅ Criação automática de pastas de destino  
✅ Processamento seguro que ignora subpastas existentes  
✅ Feedback visual dos arquivos movidos  

## 🛠️ Como Usar

1. Edite a variável `origin_folder` com o caminho da pasta que deseja organizar
2. Configure as categorias no dicionário `categories`
3. Execute o script Python
4. Seus arquivos serão classificados automaticamente!

## ⚙️ Configuração

```python
import os
import shutil

# Pasta que será organizada (altere este caminho)
origin_folder = r"C:\Users\igbal\OneDrive\Área de Trabalho\testepy"

# Categorias e extensões (personalizável)
categories = {
    'imagens': ['.jpg', '.png', '.jpeg', '.gif'],
    'documentos': ['.pdf', '.docx', '.xlsx', '.txt'],
    'planilhas': ['.csv', '.xls', '.ods'],
    'executaveis': ['.exe', '.msi'],
    'compactados': ['.zip', '.rar', '.7z']
}
