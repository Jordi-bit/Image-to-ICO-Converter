import sys, os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image


def resource_path(relative_path):
    """Obtiene la ruta absoluta del recurso, compatible con PyInstaller"""
    try:
        # PyInstaller crea una carpeta temporal donde extrae los archivos
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# ---------- Config ----------
DEFAULT_SIZES = [256, 128, 64, 48, 32, 16]
# ----------------------------

class IconConverterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Image → ICO Converter by Jordi-bit")
        self.iconbitmap(resource_path("icono.ico"))
        self.resizable(False, False)
        self.configure(padx=12, pady=12)

        self.input_files = []
        self.output_dir = os.path.expanduser("~")
        self.selected_sizes = {s: tk.BooleanVar(value=(s in DEFAULT_SIZES)) for s in DEFAULT_SIZES}
        self.custom_size_var = tk.StringVar()

        self._build_ui()

    def _build_ui(self):
        # Row 0: Input files
        frm_files = ttk.LabelFrame(self, text="Imágenes a convertir")
        frm_files.grid(row=0, column=0, sticky="ew", pady=6)
        frm_files.columnconfigure(0, weight=1)

        self.lbl_files = tk.Label(frm_files, text="Ningún archivo seleccionado", anchor="w", width=48)
        self.lbl_files.grid(row=0, column=0, padx=8, pady=6)

        btn_select_files = ttk.Button(frm_files, text="Buscar imágenes...", command=self.select_files)
        btn_select_files.grid(row=0, column=1, padx=6, pady=6)

        btn_clear = ttk.Button(frm_files, text="Limpiar", command=self.clear_files)
        btn_clear.grid(row=0, column=2, padx=6, pady=6)

        # Row 1: Output folder
        frm_out = ttk.LabelFrame(self, text="Carpeta de destino")
        frm_out.grid(row=1, column=0, sticky="ew", pady=6)
        frm_out.columnconfigure(0, weight=1)

        self.lbl_out = tk.Label(frm_out, text=self.output_dir, anchor="w", width=48)
        self.lbl_out.grid(row=0, column=0, padx=8, pady=6)

        btn_browse_out = ttk.Button(frm_out, text="Seleccionar carpeta...", command=self.select_output_dir)
        btn_browse_out.grid(row=0, column=1, padx=6, pady=6)

        # Row 2: Sizes
        frm_sizes = ttk.LabelFrame(self, text="Tamaños a incluir en el .ico")
        frm_sizes.grid(row=2, column=0, sticky="ew", pady=6)
        sizes_inner = ttk.Frame(frm_sizes)
        sizes_inner.grid(row=0, column=0, padx=8, pady=6)

        col = 0
        for s in sorted(self.selected_sizes.keys(), reverse=True):
            cb = ttk.Checkbutton(sizes_inner, text=f"{s}×{s}", variable=self.selected_sizes[s])
            cb.grid(row=0, column=col, padx=4)
            col += 1

        # custom size
        ttk.Label(frm_sizes, text="Tamaño personalizado (ej: 48,32):").grid(row=1, column=0, sticky="w", padx=8)
        ent_custom = ttk.Entry(frm_sizes, textvariable=self.custom_size_var, width=30)
        ent_custom.grid(row=2, column=0, padx=8, pady=(0,6), sticky="w")

        # Row 3: Options + Convert button
        frm_actions = ttk.Frame(self)
        frm_actions.grid(row=3, column=0, sticky="ew", pady=6)
        frm_actions.columnconfigure(0, weight=1)

        self.btn_convert = ttk.Button(frm_actions, text="Convertir a .ico", command=self.convert)
        self.btn_convert.grid(row=0, column=0, sticky="w", padx=2)

        self.progress = ttk.Progressbar(frm_actions, length=300, mode="determinate")
        self.progress.grid(row=0, column=1, padx=6)

        self.lbl_status = ttk.Label(self, text="", anchor="w")
        self.lbl_status.grid(row=4, column=0, sticky="w")

    def select_files(self):
        files = filedialog.askopenfilenames(
            title="Selecciona imágenes",
            filetypes=[("Imagenes", ("*.png","*.jpg","*.jpeg","*.bmp","*.gif","*.tif","*.tiff")), ("Todos los archivos", "*.*")],
        )
        if files:
            self.input_files = list(files)
            self.lbl_files.config(text=f"{len(self.input_files)} archivo(s) seleccionados")
        else:
            # no change
            pass

    def clear_files(self):
        self.input_files = []
        self.lbl_files.config(text="Ningún archivo seleccionado")

    def select_output_dir(self):
        d = filedialog.askdirectory(title="Selecciona carpeta de destino", initialdir=self.output_dir)
        if d:
            self.output_dir = d
            self.lbl_out.config(text=self.output_dir)

    def _parse_sizes(self):
        sizes = []
        for s, var in self.selected_sizes.items():
            if var.get():
                sizes.append((s, s))
        # parse custom sizes
        custom = self.custom_size_var.get().strip()
        if custom:
            # support comma separated numbers
            parts = [p.strip() for p in custom.split(",") if p.strip()]
            for p in parts:
                if p.isdigit():
                    v = int(p)
                    if v > 0:
                        sizes.append((v, v))
        # deduplicate and sort descending
        sizes = list({(w,h) for (w,h) in sizes})
        sizes.sort(reverse=True)
        return sizes

    def convert(self):
        if not self.input_files:
            messagebox.showwarning("Atención", "No has seleccionado imágenes.")
            return

        sizes = self._parse_sizes()
        if not sizes:
            messagebox.showwarning("Atención", "Selecciona al menos un tamaño para el .ico.")
            return

        total = len(self.input_files)
        self.progress['maximum'] = total
        self.progress['value'] = 0
        self.btn_convert.config(state="disabled")
        self.lbl_status.config(text="Convirtiendo...")

        success_count = 0
        errors = []

        for idx, infile in enumerate(self.input_files, start=1):
            try:
                with Image.open(infile) as im:
                    # Convert to RGBA to preserve transparency, fallback if not supported
                    img = im.convert("RGBA")

                    # Prepare sizes list for PIL
                    size_tuples = sizes  # e.g. [(256,256),(128,128),...]
                    # output path: same basename, .ico extension
                    base = os.path.splitext(os.path.basename(infile))[0]
                    out_path = os.path.join(self.output_dir, base + ".ico")

                    # PIL expects sizes as list of tuples under 'sizes' argument
                    img.save(out_path, format="ICO", sizes=size_tuples)
                success_count += 1
            except Exception as e:
                errors.append(f"{infile}: {e}")

            self.progress['value'] = idx
            self.update_idletasks()

        self.btn_convert.config(state="normal")
        self.lbl_status.config(text=f"Listo. {success_count}/{total} convertidos.")
        if errors:
            err_text = "\n".join(errors[:10])
            messagebox.showwarning("Algunos errores", f"Hubo errores en {len(errors)} archivo(s). Ejemplos:\n{err_text}")
        else:
            messagebox.showinfo("Éxito", f"Se han convertido {success_count} archivo(s) correctamente.\nGuardados en:\n{self.output_dir}")

if __name__ == "__main__":
    app = IconConverterApp()
    app.mainloop()
