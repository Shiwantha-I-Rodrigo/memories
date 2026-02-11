# Memories 📸

**Memories** is a lightweight Python image viewer that randomly selects photos from organized albums and displays them in a simple, elegant interface.

It also allows you to **drill down into any album** by clicking on a displayed image, making it easy to explore your photo collection organically.

---

## ❤️ Why “Memories”?

Instead of searching for a specific photo, *Memories* helps you rediscover moments you may have forgotten — one random image at a time.

---

## ✨ Features

* 🎲 **Random Image Selection** from multiple organized photo albums
* 📂 **Album Navigation** — click an image to browse its full album
* 🖼️ **Wide Image Format Support**
    + JPEG / JPG
    + PNG
    + BMP
    + WebP
    + TIFF
    + Animated GIFs
* ⚡ Lightweight and fast
* 🐍 Written entirely in Python

---

## 🗂️ How It Works

1. The app scans organized photo album directories.
2. It randomly selects images across albums.
3. Selected images are displayed in the viewer.
4. Clicking on a displayed image opens its containing album for browsing in the app.

This design helps you rediscover photos naturally - like flipping through memories at random.

---

## 📦 Installation

### 1. Clone the Repository

```
git clone https://github.com/Shiwantha-I-Rodrigo/memories.git
cd memories
```

### 2. Create a Virtual Environment

```
python -m venv env
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```
pip install pillow
```

---

## 🚀 Running the App

```
python viewer.py
```

---

## 📁 Project Structure

```
memories/
│
├── gallery/
│   ├── vacation_2023/  # Example
│   ├── family/         # Example
│   └── pets/           # Example
│
├── src
│   ├── back.png
│   └── forward.png
│
├── env
├── viewer.py
├── logo.png
├── README.md
└── .gitignore
```

---

## 🛠️ Built With

* Python 3.x
* Pillow
* Tkinter

---

## 💡 Future Enhancements

* Slideshow mode
* Smart memory resurfacing (using date)
* Tag-based filtering

---

## 📄 License

Copyright 2026 Shiwantha-I-Rodrigo

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

---