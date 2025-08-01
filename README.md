# 🎧 YouTube para MP3 — Ouça vídeos onde quiser!

Sabe aqueles vídeos do YouTube que você adora, mas não consegue assistir por falta de tempo?  
Agora você pode baixar **somente o áudio em formato `.mp3`** e escutar onde quiser: no carro, na academia, no fone, etc. 🎶

---

## 🚀 Como usar

### 1. Clone o repositório e execute o script

Certifique-se de estar no **Windows** com o [PowerShell](https://learn.microsoft.com/en-us/powershell/) disponível.  
Dentro da pasta do projeto, rode:

```powershell
.\build.ps1
```

Isso criará uma pasta `dist/` com o executável:

```
dist/YouTubeToMP3.exe
```

---

## 📦 Baixar `ffmpeg.exe` (necessário para converter vídeos em `.mp3`)

### 🔽 Passo 1: Baixe o ZIP

Acesse o site oficial:

🔗 [https://www.gyan.dev/ffmpeg/builds/](https://www.gyan.dev/ffmpeg/builds/)

Baixe o arquivo:

```
ffmpeg-release-essentials.zip
```

### 📁 Passo 2: Extraia o `ffmpeg.exe`

- Extraia o `.zip` baixado.  
- Navegue até a pasta `bin/`.  
- Copie apenas o arquivo `ffmpeg.exe`.  
- Cole o `ffmpeg.exe` **na mesma pasta onde está o `YouTubeToMP3.exe`** (sem subpastas!).

> ✅ Isso é necessário para que a conversão de áudio funcione corretamente.

---

## 🖼️ Interface do App

Assim que tudo estiver pronto, ao executar o app, ele será aberto como na imagem abaixo:

![App Inicial](/assets/app.png)

---

## 🔗 Como baixar os áudios

1. Cole os links dos vídeos do YouTube.  
2. Clique no botão **Adicionar Link**.  
3. Depois, clique em **Fazer Download**.

🎯 Veja como fica com links adicionados:

![App com Links](/assets/app_com_links.png)

---

## 🛠️ Gerando o `.exe` com PyInstaller

Se quiser gerar o `.exe` manualmente, use o [PyInstaller](https://pyinstaller.org/):

Instale:

```bash
pip install pyinstaller
```

Execute o comando:

```bash
pyinstaller --noconfirm --onefile --windowed --icon=icon.ico app.py
```

Isso criará a pasta `dist/` com o `YouTubeToMP3.exe`.

> 📌 Certifique-se de ter os arquivos necessários (ícone, `.py`, e o `ffmpeg.exe` no mesmo diretório) antes de empacotar.

---

## 🎉 Pronto!

Agora é só curtir seus áudios offline com simplicidade, rapidez e uma interface leve e intuitiva.
