# Image to ICO Converter (Python GUI)

Conversor de imágenes a iconos `.ico` con interfaz gráfica en Python (Tkinter).  
Permite seleccionar imágenes, definir tamaños y generar archivos `.ico` listos para usar en Windows.

---

## 📦 Características

- Selección de **una o varias imágenes**.
- Elección de **carpeta de destino** para los `.ico`.
- Selección de **tamaños estándar** (16, 32, 48, 64, 128, 256) o **tamaños personalizados**.
- **Conversión en lote** de múltiples imágenes.
- Mantiene transparencia si la imagen original la tiene.
- Interfaz gráfica simple y limpia.
- Puede generar un ejecutable `.exe` portátil para Windows.

---
## 🎨 Capturas de pantalla / GIF

**Interfaz principal:**

![Captura GUI](./images/captura.png)

---

## 🛠 Requisitos

- Python 3.7 o superior
- Biblioteca **Pillow**  
  ```bash
  pip install pillow

## 💡 Tips y buenas prácticas

- Usa imágenes grandes (512×512 o más) para iconos de alta calidad.

- Evita tamaños mayores que la imagen original si no quieres pixelado.

- Para cambiar el icono de la ventana de la GUI, edita:

```bash
self.iconbitmap("icono.ico")
```
---

## ❓ Preguntas frecuentes (FAQ)

- Q1: Puedo convertir carpetas enteras automáticamente?
A: Sí, modificando el script con os.walk().

- Q2: Qué formatos de imagen soporta?
A: PNG, JPG/JPEG, BMP, GIF, TIFF.

- Q3: Cómo mantener transparencia?
A: Usa PNG con transparencia; el .ico generado la preservará.

- Q4: El ejecutable funciona en máquinas sin Python?
A: Sí, con PyInstaller y --onefile.

---

## 📝 Licencia

- MIT License – uso personal o comercial permitido. Sin garantía.

---

## 👨‍💻 Autor

- Jordi-bit – GitHub 
