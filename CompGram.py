
from __future__ import annotations
import tkinter as tk
from tkinter import ttk, messagebox
import re

ACCENT_CHARS = set("áéíóúüñÁÉÍÓÚÜÑ")

BG = "#070410"        # negro azulado
PANEL = "#0F0A1F"     # morado oscuro
ACCENT1 = "#A100FF"   # morado
ACCENT2 = "#FF2DAA"   # rosa
ACCENT3 = "#00C2FF"   # azul
TEXT = "#F2F2F7"      # casi blanco
MUTED = "#B8B8C8"

EXAMPLE1 = ['Computadoras', 'silla', 'Teclados', 'mouse', 'Pantalla', 'impresoras', 'Cámara', 'cables', 'Baterías', 'audífonos', 'Micrófono', 'ventiladores', 'Lampara', 'cuadernos', 'plumas', 'libro', 'Mesa', 'Sofás', 'zapatos', 'calcetines', 'teléfono', 'Tazas', 'vasos', 'Coches', 'motos', 'bicicleta', 'árboles', 'flores', 'camión', 'relojes']
EXAMPLE2 = ['computadoraz', 'sillaa', 'tecladoz', 'mousE', 'pantayla', 'impresorass', 'camára', 'cavles', 'bateriaas', 'audifonos', 'microfono', 'ventiladorres', 'lamapra', 'cuadernoss', 'plumma', 'livro', 'meza', 'sofass', 'sapatos', 'calsetines', 'telefonó', 'tazzas', 'basos', 'coches', 'motoss', 'bicicletaz', 'arboless', 'florez', 'camion', 'relojes']


def has_accents(s: str) -> bool:
    return any(ch in ACCENT_CHARS for ch in s)

def normalize_spaces(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()

def infer_number(word: str) -> str:
    w = word.strip()
    if len(w) >= 2 and w.lower().endswith("s"):
        return "plural"
    return "singular"

def infer_gender(word: str) -> str:
    w = word.lower()
    if w.endswith("as") or w.endswith("a"):
        return "femenino"
    if w.endswith("os") or w.endswith("o"):
        return "masculino"
    return "neutral"

def choose_article(number: str, gender: str) -> str:
    if number == "plural":
        if gender == "femenino":
            return "las"
        if gender == "masculino":
            return "los"
        return "los/las"
    if gender == "femenino":
        return "la"
    if gender == "masculino":
        return "el"
    return "el/la"

def analyze_object(obj: str) -> dict:
    obj_norm = normalize_spaces(obj)
    number = infer_number(obj_norm)
    gender = infer_gender(obj_norm)
    article = choose_article(number, gender)

    phrase = f"{article} {obj_norm}"
    words = len(phrase.split())
    letters = len(phrase)  # incluye espacios
    accents = has_accents(obj_norm)

    return {
        "objeto": obj_norm,
        "articulo": article,
        "frase": phrase,
        "numero": number,
        "palabras": words,
        "letras": letters,
        "acentos": "si" if accents else "no",
        "mayus": phrase.upper(),
        "minus": phrase.lower(),
        "genero": gender,
    }

class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Practica Examen - Compilador Gramatical (Tkinter)")
        self.geometry("1180x760")
        self.minsize(1060, 680)

        self.configure(bg=BG)
        self._build_style()
        self._build_ui()

    def _build_style(self) -> None:
        self.style = ttk.Style(self)
        try:
            if "clam" in self.style.theme_names():
                self.style.theme_use("clam")
        except Exception:
            pass

        # Fuentes grandes
        self.font_h = ("Helvetica", 18, "bold")
        self.font_sub = ("Helvetica", 12, "bold")
        self.font_body = ("Helvetica", 12)
        self.font_mono = ("Menlo", 12)

        # Estilos ttk
        self.style.configure("Root.TFrame", background=BG)
        self.style.configure("Panel.TFrame", background=PANEL, relief="flat")
        self.style.configure("Header.TLabel", background=BG, foreground=TEXT, font=self.font_h)
        self.style.configure("Sub.TLabel", background=BG, foreground=MUTED, font=("Helvetica", 11))
        self.style.configure("PanelTitle.TLabel", background=PANEL, foreground=TEXT, font=self.font_sub)

        self.style.configure(
            "Cyber.TButton",
            font=("Helvetica", 12, "bold"),
            padding=(14, 10),
            background=ACCENT1,
            foreground=TEXT,
        )
        self.style.map(
            "Cyber.TButton",
            background=[("active", ACCENT2), ("pressed", ACCENT3)],
            foreground=[("disabled", MUTED)],
        )

        self.style.configure(
            "Ghost.TButton",
            font=("Helvetica", 12, "bold"),
            padding=(14, 10),
            background=PANEL,
            foreground=TEXT,
            borderwidth=1,
        )
        self.style.map(
            "Ghost.TButton",
            background=[("active", "#1C1436"), ("pressed", "#221A42")],
        )

        self.style.configure(
            "Cyber.Treeview",
            font=("Helvetica", 11),
            rowheight=30,
            background="#0B0720",
            fieldbackground="#0B0720",
            foreground=TEXT,
            bordercolor=ACCENT3,
            borderwidth=1,
        )
        self.style.configure(
            "Cyber.Treeview.Heading",
            font=("Helvetica", 11, "bold"),
            background="#140C2A",
            foreground=TEXT,
            relief="flat",
        )
        self.style.map("Cyber.Treeview.Heading", background=[("active", "#1B1036")])

        self.style.configure("Status.TLabel", background=BG, foreground=MUTED, font=("Helvetica", 11, "italic"))

    def _build_ui(self) -> None:
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        header = ttk.Frame(self, style="Root.TFrame", padding=(14, 14))
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)

        ttk.Label(header, text="COMPILADOR GRAMATICAL", style="Header.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(
            header,
            text="Articulos (el/la/los/las) + analisis lexico/sintactico/semantico (heuristico)",
            style="Sub.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(6, 0))

        btn_bar = ttk.Frame(header, style="Root.TFrame")
        btn_bar.grid(row=0, column=1, rowspan=2, sticky="e")

        ttk.Button(btn_bar, text="Cargar Ejemplo 1", style="Ghost.TButton", command=self.load_example1).grid(
            row=0, column=0, padx=(0, 10)
        )
        ttk.Button(btn_bar, text="Cargar Ejemplo 2", style="Ghost.TButton", command=self.load_example2).grid(
            row=0, column=1, padx=(0, 10)
        )
        ttk.Button(btn_bar, text="Analizar", style="Cyber.TButton", command=self.on_analyze).grid(
            row=0, column=2, padx=(0, 10)
        )
        ttk.Button(btn_bar, text="Limpiar", style="Ghost.TButton", command=self.on_clear).grid(row=0, column=3)

        body = ttk.PanedWindow(self, orient=tk.HORIZONTAL)
        body.grid(row=1, column=0, sticky="nsew", padx=14, pady=(0, 14))

        # Panel izquierdo
        left = ttk.Frame(body, style="Panel.TFrame", padding=12)
        left.columnconfigure(0, weight=1)
        left.rowconfigure(2, weight=1)
        body.add(left, weight=1)

        ttk.Label(left, text="Entrada (30 objetos, 1 por linea)", style="PanelTitle.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(
            left,
            text="Tip: usa Ejemplo 1/2 para demo rapida.",
            background=PANEL,
            foreground=MUTED,
            font=("Helvetica", 11),
        ).grid(row=1, column=0, sticky="w", pady=(6, 8))

        self.txt_in = tk.Text(
            left,
            wrap="word",
            height=18,
            undo=True,
            bg="#08051A",
            fg=TEXT,
            insertbackground=ACCENT3,
            font=self.font_mono,
            relief="flat",
            padx=10,
            pady=10,
        )
        self.txt_in.grid(row=2, column=0, sticky="nsew")
        sb = ttk.Scrollbar(left, orient="vertical", command=self.txt_in.yview)
        sb.grid(row=2, column=1, sticky="ns")
        self.txt_in.configure(yscrollcommand=sb.set)

        # Panel derecho
        right = ttk.Frame(body, style="Panel.TFrame", padding=12)
        right.columnconfigure(0, weight=1)
        right.rowconfigure(1, weight=1)
        body.add(right, weight=2)

        ttk.Label(right, text="Resultados (doble clic para detalle)", style="PanelTitle.TLabel").grid(
            row=0, column=0, sticky="w"
        )

        cols = ("#", "Objeto", "Articulo", "Numero", "Genero", "Palabras", "Letras", "Acentos")
        self.tree = ttk.Treeview(right, columns=cols, show="headings", height=12, style="Cyber.Treeview")
        for c in cols:
            self.tree.heading(c, text=c)

        self.tree.column("#", width=55, anchor="center")
        self.tree.column("Objeto", width=240)
        self.tree.column("Articulo", width=90, anchor="center")
        self.tree.column("Numero", width=90, anchor="center")
        self.tree.column("Genero", width=110, anchor="center")
        self.tree.column("Palabras", width=90, anchor="center")
        self.tree.column("Letras", width=80, anchor="center")
        self.tree.column("Acentos", width=80, anchor="center")

        self.tree.grid(row=1, column=0, sticky="nsew", pady=(10, 12))
        sb2 = ttk.Scrollbar(right, orient="vertical", command=self.tree.yview)
        sb2.grid(row=1, column=1, sticky="ns", pady=(10, 12))
        self.tree.configure(yscrollcommand=sb2.set)
        self.tree.bind("<Double-1>", self.on_row_double_click)

        self.txt_out = tk.Text(
            right,
            wrap="word",
            height=10,
            state="disabled",
            bg="#08051A",
            fg=TEXT,
            insertbackground=ACCENT2,
            font=self.font_mono,
            relief="flat",
            padx=10,
            pady=10,
        )
        self.txt_out.grid(row=2, column=0, sticky="nsew")
        sb3 = ttk.Scrollbar(right, orient="vertical", command=self.txt_out.yview)
        sb3.grid(row=2, column=1, sticky="ns")
        self.txt_out.configure(yscrollcommand=sb3.set)

        footer = ttk.Frame(self, style="Root.TFrame", padding=(14, 0, 14, 10))
        footer.grid(row=2, column=0, sticky="ew")
        self.lbl_status = ttk.Label(
            footer, text="Listo. Carga un ejemplo o escribe 30 objetos.", style="Status.TLabel"
        )
        self.lbl_status.grid(row=0, column=0, sticky="w")

    def _set_detail(self, s: str) -> None:
        self.txt_out.configure(state="normal")
        self.txt_out.delete("1.0", "end")
        self.txt_out.insert("1.0", s)
        self.txt_out.configure(state="disabled")

    def _fill_input(self, items: list[str]) -> None:
        self.txt_in.delete("1.0", "end")
        self.txt_in.insert("1.0", "\n".join(items) + "\n")
        self.lbl_status.configure(text=f"Cargados {len(items)} objetos en la entrada.")

    def load_example1(self) -> None:
        self._fill_input(EXAMPLE1)

    def load_example2(self) -> None:
        self._fill_input(EXAMPLE2)

    def _get_objects(self) -> list[str]:
        raw = self.txt_in.get("1.0", "end").splitlines()
        return [normalize_spaces(x) for x in raw if normalize_spaces(x)]

    def on_clear(self) -> None:
        self.txt_in.delete("1.0", "end")
        for item in self.tree.get_children():
            self.tree.delete(item)
        self._set_detail("")
        self.lbl_status.configure(text="Listo. Carga un ejemplo o escribe 30 objetos.")

    def on_analyze(self) -> None:
        objs = self._get_objects()
        if len(objs) != 30:
            messagebox.showerror(
                "Error",
                f"Debes capturar exactamente 30 objetos (1 por linea).\nActualmente: {len(objs)}.",
            )
            return

        for item in self.tree.get_children():
            self.tree.delete(item)
        self._set_detail("")

        for i, obj in enumerate(objs, start=1):
            data = analyze_object(obj)
            self.tree.insert(
                "",
                "end",
                values=(
                    i,
                    data["objeto"],
                    data["articulo"],
                    data["numero"],
                    data["genero"],
                    data["palabras"],
                    data["letras"],
                    data["acentos"],
                ),
            )

        self.lbl_status.configure(text="Analisis completo: 30 objetos procesados.")

    def on_row_double_click(self, _evt=None) -> None:
        item_id = self.tree.focus()
        if not item_id:
            return
        vals = self.tree.item(item_id, "values")
        n, obj, *_ = vals

        data = analyze_object(obj)
        report = (
            f"#{n}\n"
            f"Objeto: {data['objeto']}\n"
            f"Articulo: {data['articulo']}\n"
            f"Frase: {data['frase']} / {data['numero']}\n"
            f"Palabras: {data['palabras']}\n"
            f"Letras: {data['letras']} incluyendo espacios\n"
            f"\n{data['mayus']}\n"
            f"{data['minus']}\n"
            f"\nGenero: {data['genero']}\n"
            f"Acentos/simbolos: {data['acentos']}\n"
        )
        self._set_detail(report)

def main() -> None:
    app = App()
    app.mainloop()

if __name__ == "__main__":
    main()