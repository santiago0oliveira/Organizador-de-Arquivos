#  Organizador de Arquivos por Extensão | File Organizer by Extension

Um script e executável em Python que varre um diretório automaticamente e organiza arquivos soltos em subpastas categorizadas de acordo com suas extensões.

A Python script and executable that automatically scans a directory and organizes loose files into categorized subfolders based on their extensions.

---

## Português

### 📋 Descrição
Este script detecta o local onde está armazenado (ou um diretório alvo especificado) e move os arquivos soltos para subpastas dedicadas baseando-se em seus tipos (Ex: imagens, documentos, audio, videos, arquivos_compactados, codigo, executaveis). Ele evita a perda de dados renomeando automaticamente arquivos com nomes duplicados por meio de um contador numérico.

### 🛠️ Pré-requisitos
- Python 3.x instalado.
- Nenhuma biblioteca externa é necessária para rodar o script (ele utiliza recursos nativos como `pathlib`, `shutil`, `argparse` e `time`).
- Para gerar o executável (`.exe`), você precisará do **PyInstaller**:
  ```bash
  pip install pyinstaller
  ```

### 🚀 Como Executar (Script)
Execute o script diretamente pelo seu terminal:
```bash
python organiza.py
```

#### ⚙️ Argumentos Opcionais:
- **Simular sem mover nenhum arquivo:**
  ```bash
  python organiza.py --dry-run
  ```
- **Executar repetidamente a cada N minutos:**
  ```bash
  python organiza.py --intervalo 5
  ```
- **Especificar uma pasta de destino diferente:**
  ```bash
  python organiza.py /caminho/da/pasta/alvo
  ```

### 📦 Como Gerar o Executável (.exe)
Para empacotar este script em um arquivo `.exe` independente (permitindo que você o execute com dois cliques em qualquer pasta no Windows sem precisar do Python instalado), execute:
```bash
pyinstaller --onefile organiza.py
```
Após o término do processo, o executável final estará disponível dentro da pasta `dist/`.

## English

### 📋 Description
This script detects its own location (or a specified target directory) and moves files into distinct folders based on their types (e.g., Images, Documents, Audio, Video, Compressed, Code, Executables). It safely avoids overwriting existing files by appending a numerical counter if duplicate names are found.

### 🛠️ Prerequisites
- Python 3.x installed.
- No external runtime libraries are required (it uses native libraries like `pathlib`, `shutil`, `argparse`, and `time`).
- To build the executable (`.exe`), you need **PyInstaller**:
  ```bash
  pip install pyinstaller
  ```

### 🚀 How to Run (Script)
Run the script directly via your terminal:
```bash
python organiza.py
```

#### ⚙️ Optional Arguments:
- **Simulate without moving files:**
  ```bash
  python organiza.py --dry-run
  ```
- **Run automatically every N minutes:**
  ```bash
  python organiza.py --intervalo 5
  ```
- **Specify a different target directory:**
  ```bash
  python organiza.py /path/to/target/folder
  ```

### 📦 How to Generate the Executable (.exe)
To package this script into a standalone `.exe` file (so you can double-click it in any folder on Windows without needing Python installed), run:
```bash
pyinstaller --onefile organiza.py
```
Once completed, the standalone executable will be available inside the `dist/` directory.
