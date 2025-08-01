# Caminho para o executável ffmpeg que será incluído no .exe
$ffmpegPath = "ffmpeg.exe"

# Nome final do .exe que será gerado
$nomeDoExe = "YouTubeToMP3"

# Script principal da aplicação
$mainScript = "main.py"

# 1. Instala as dependências necessárias
Write-Host "Instalando dependências do requirements.txt..."
pip install -r requirements.txt

# 2. Define os argumentos para o PyInstaller
$arguments = @(
    "--noconfirm",
    "--onefile",
    "--windowed",
    "--name", $nomeDoExe,
    "--add-data", "$ffmpegPath;.",
    "--hidden-import=tkinter",
    "--hidden-import=ttkbootstrap",
    "--hidden-import=yt_dlp",
    "--hidden-import=yt_dlp.utils",
    $mainScript
)

# 3. Executa o PyInstaller com os argumentos definidos
Write-Host "Executando build com PyInstaller..."
& pyinstaller @arguments
