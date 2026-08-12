import math
import customtkinter as ctk
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import messagebox
import sys

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SoftwareMecanicaSuelos(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("SOFTWARE DE MECÁNICA DE SUELOS PRO")
        self.geometry("1200x600")
        self.minsize(1000, 400)

        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        for F in (MenuPrincipal, RelacionesVolumetricas, Granulometria, ClasificacionSuelos, LimitesAtterberg, Compactacion):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("MenuPrincipal")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

    def salir_programa(self):
        plt.close('all')
        self.quit()    
        self.destroy()  
        sys.exit(0)

class MenuPrincipal(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller

        lbl_titulo = ctk.CTkLabel(self, text="SOFTWARE DE MECÁNICA DE SUELOS", font=ctk.CTkFont(size=28, weight="bold"))
        lbl_titulo.pack(pady=(80, 50))

        btn_relaciones = ctk.CTkButton(self, text="Relaciones Volumétricas", width=250, height=40,
                                      command=lambda: controller.show_frame("RelacionesVolumetricas"))
        btn_relaciones.pack(pady=10)

        btn_granulometria = ctk.CTkButton(self, text="Granulometría", width=250, height=40,
                                          command=lambda: controller.show_frame("Granulometria"))
        btn_granulometria.pack(pady=10)

        btn_clasificacion = ctk.CTkButton(self, text="Clasificación SUCS / AASHTO", width=250, height=40,
                                          command=lambda: controller.show_frame("ClasificacionSuelos"))
        btn_clasificacion.pack(pady=10)

        btn_limites = ctk.CTkButton(self, text="Límites de Atterberg", width=250, height=40,
                                    command=lambda: controller.show_frame("LimitesAtterberg"))
        btn_limites.pack(pady=10)

        btn_compactacion = ctk.CTkButton(self, text="Ensayo Proctor (Compactación)", width=250, height=40,
                                         command=lambda: controller.show_frame("Compactacion"))
        btn_compactacion.pack(pady=10)

        
        btn_salir = ctk.CTkButton(self, text="Salir del programa", width=250, height=40, 
                                  fg_color="#8B0000", hover_color="#5C0000", command=self.controller.salir_programa)
        btn_salir.pack(pady=(40, 10))

class RelacionesVolumetricas(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        top_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_frame.pack(fill="x", padx=20, pady=10)
        btn_volver = ctk.CTkButton(top_frame, text="← Menú", width=80, command=lambda: controller.show_frame("MenuPrincipal"))
        btn_volver.pack(side="left")
        lbl_titulo = ctk.CTkLabel(top_frame, text="RELACIONES VOLUMÉTRICAS", font=ctk.CTkFont(size=20, weight="bold"))
        lbl_titulo.pack(side="left", padx=20)

        form_frame = ctk.CTkFrame(self)
        form_frame.pack(pady=10, padx=20, fill="x")

        ctk.CTkLabel(form_frame, text="Humedad w (%):").grid(row=0, column=0, padx=10, pady=8, sticky="e")
        self.entry_w = ctk.CTkEntry(form_frame, width=120)
        self.entry_w.grid(row=0, column=1, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Gravedad Esp. (Gs):").grid(row=0, column=2, padx=10, pady=8, sticky="e")
        self.entry_gs = ctk.CTkEntry(form_frame, width=120)
        self.entry_gs.grid(row=0, column=3, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Rel. Vacíos (e):").grid(row=1, column=0, padx=10, pady=8, sticky="e")
        self.entry_e = ctk.CTkEntry(form_frame, width=120)
        self.entry_e.grid(row=1, column=1, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Porosidad n (%):").grid(row=1, column=2, padx=10, pady=8, sticky="e")
        self.entry_n = ctk.CTkEntry(form_frame, width=120)
        self.entry_n.grid(row=1, column=3, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Saturación S (%):").grid(row=2, column=0, padx=10, pady=8, sticky="e")
        self.entry_s = ctk.CTkEntry(form_frame, width=120)
        self.entry_s.grid(row=2, column=1, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Compacidad Dr (%):").grid(row=2, column=2, padx=10, pady=8, sticky="e")
        self.entry_dr = ctk.CTkEntry(form_frame, width=120)
        self.entry_dr.grid(row=2, column=3, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Peso Húmedo (Wm):").grid(row=3, column=0, padx=10, pady=8, sticky="e")
        self.entry_wm = ctk.CTkEntry(form_frame, width=120)
        self.entry_wm.grid(row=3, column=1, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Peso Seco (Ws):").grid(row=3, column=2, padx=10, pady=8, sticky="e")
        self.entry_ws = ctk.CTkEntry(form_frame, width=120)
        self.entry_ws.grid(row=3, column=3, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Volumen Total (V):").grid(row=4, column=0, padx=10, pady=8, sticky="e")
        self.entry_v = ctk.CTkEntry(form_frame, width=120)
        self.entry_v.grid(row=4, column=1, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Dens. Húmeda (γ):").grid(row=4, column=2, padx=10, pady=8, sticky="e")
        self.entry_gamma = ctk.CTkEntry(form_frame, width=120)
        self.entry_gamma.grid(row=4, column=3, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Dens. Seca (γd):").grid(row=5, column=0, padx=10, pady=8, sticky="e")
        self.entry_gammad = ctk.CTkEntry(form_frame, width=120)
        self.entry_gammad.grid(row=5, column=1, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Rel. Vacíos Max (emax):").grid(row=6, column=0, padx=10, pady=8, sticky="e")
        self.entry_emax = ctk.CTkEntry(form_frame, width=120)
        self.entry_emax.grid(row=6, column=1, padx=10, pady=8)

        ctk.CTkLabel(form_frame, text="Rel. Vacíos Min (emin):").grid(row=6, column=2, padx=10, pady=8, sticky="e")
        self.entry_emin = ctk.CTkEntry(form_frame, width=120)
        self.entry_emin.grid(row=6, column=3, padx=10, pady=8)

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=15)
        btn_calc = ctk.CTkButton(btn_frame, text="Calcular Faltantes", command=self.calcular, width=150)
        btn_calc.grid(row=0, column=0, padx=10)
        btn_limpiar = ctk.CTkButton(btn_frame, text="Limpiar Datos", command=self.limpiar, width=150, fg_color="#8B0000", hover_color="#5C0000")
        btn_limpiar.grid(row=0, column=1, padx=10)

    def limpiar(self):
        entradas = [self.entry_w, self.entry_gs, self.entry_e, self.entry_n, self.entry_s, 
                    self.entry_dr, self.entry_wm, self.entry_ws, self.entry_v, 
                    self.entry_gamma, self.entry_gammad, self.entry_emax, self.entry_emin]
        for entry in entradas: entry.delete(0, 'end')

    def calcular(self):
        def get_val(entry):
            try: return float(entry.get()) if entry.get() else None
            except ValueError: return None

        w, Gs, e, n, S, Wm, Ws, V, gamma, gamma_d, emax, emin, Dr = [get_val(x) for x in [self.entry_w, self.entry_gs, self.entry_e, self.entry_n, self.entry_s, self.entry_wm, self.entry_ws, self.entry_v, self.entry_gamma, self.entry_gammad, self.entry_emax, self.entry_emin, self.entry_dr]]

        for _ in range(5):
            if w is None and Wm is not None and Ws is not None and Ws != 0: w = ((Wm - Ws) / Ws) * 100
            if gamma is None and Wm is not None and V is not None and V != 0: gamma = Wm / V
            if gamma_d is None and Ws is not None and V is not None and V != 0: gamma_d = Ws / V
            if gamma is None and gamma_d is not None and w is not None: gamma = gamma_d * (1 + (w / 100))
            if gamma_d is None and gamma is not None and w is not None: gamma_d = gamma / (1 + (w / 100))
            if w is None and gamma is not None and gamma_d is not None and gamma_d != 0: w = ((gamma / gamma_d) - 1) * 100
            if e is None and n is not None and n != 100: e = n / (100 - n)
            if n is None and e is not None: n = (e / (1 + e)) * 100
            if gamma_d is None and Gs is not None and e is not None: gamma_d = Gs / (1 + e)
            if e is None and Gs is not None and gamma_d is not None and gamma_d != 0: e = (Gs / gamma_d) - 1
            if Gs is None and gamma_d is not None and e is not None: Gs = gamma_d * (1 + e)
            if S is None and w is not None and Gs is not None and e is not None and e != 0: S = ((w / 100) * Gs / e) * 100
            if e is None and S is not None and S != 0 and w is not None and Gs is not None: e = ((w / 100) * Gs) / (S / 100)
            if w is None and S is not None and e is not None and Gs is not None and Gs != 0: w = ((S / 100) * e / Gs) * 100
            if Dr is None and e is not None and emax is not None and emin is not None and (emax - emin) != 0: Dr = ((emax - e) / (emax - emin)) * 100
            if e is None and Dr is not None and emax is not None and emin is not None: e = emax - (Dr / 100) * (emax - emin)

        def set_val(entry, val):
            if val is not None:
                entry.delete(0, 'end')
                entry.insert(0, f"{val:.2f}")

        for entry, val in zip([self.entry_w, self.entry_gs, self.entry_e, self.entry_n, self.entry_s, self.entry_wm, self.entry_ws, self.entry_v, self.entry_gamma, self.entry_gammad, self.entry_emax, self.entry_emin, self.entry_dr], [w, Gs, e, n, S, Wm, Ws, V, gamma, gamma_d, emax, emin, Dr]): set_val(entry, val)

class Granulometria(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.tamices = [
            ("3\"", 76.2), ("2\"", 50.8), ("1 1/2\"", 38.1), ("1\"", 25.4),
            ("3/4\"", 19.05), ("1/2\"", 12.7), ("3/8\"", 9.5), ("1/4\"", 6.35), 
            ("#4", 4.75), ("#10", 2.0), ("#20", 0.85), ("#30", 0.60), 
            ("#40", 0.425), ("#60", 0.25), ("#100", 0.15), ("#140", 0.106), 
            ("#200", 0.075), ("Fondo", 0.0)
        ]
        
        self.entradas_peso_gruesos = []
        self.entradas_peso_finos = []
        self.entradas_ret_ind = []
        self.entradas_ret_acum = []
        self.entradas_pasante = []

        top_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_frame.pack(fill="x", padx=10, pady=5)
        btn_volver = ctk.CTkButton(top_frame, text="← Menú", width=80, command=lambda: controller.show_frame("MenuPrincipal"))
        btn_volver.pack(side="left")
        lbl_titulo = ctk.CTkLabel(top_frame, text="ANÁLISIS GRANULOMÉTRICO", font=ctk.CTkFont(size=20, weight="bold"))
        lbl_titulo.pack(side="left", padx=20)

        datos_frame = ctk.CTkFrame(self)
        datos_frame.pack(fill="x", padx=10, pady=5)
        ctk.CTkLabel(datos_frame, text="Proyecto:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        ctk.CTkEntry(datos_frame, width=250).grid(row=0, column=1, padx=10, pady=5)
        ctk.CTkLabel(datos_frame, text="Fecha:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        fecha_entry = ctk.CTkEntry(datos_frame, width=250)
        fecha_entry.grid(row=1, column=1, padx=10, pady=5)
        fecha_entry.insert(0, "03/07/2026")

        ctrl_frame = ctk.CTkFrame(self, fg_color="transparent")
        ctrl_frame.pack(fill="x", padx=10, pady=5)
        btn_generar = ctk.CTkButton(ctrl_frame, text="Generar Tabla y Gráfica", command=self.generar_curva)
        btn_generar.pack(side="left", padx=10)
        btn_copiar_pasantes = ctk.CTkButton(ctrl_frame, text="Copiar Datos a Clasificación", command=self.copiar_pasantes_a_clasificacion)
        btn_copiar_pasantes.pack(side="left", padx=10)
        
        btn_limpiar = ctk.CTkButton(ctrl_frame, text="Limpiar Datos", command=self.limpiar, fg_color="#8B0000", hover_color="#5C0000")
        btn_limpiar.pack(side="left", padx=10)

        bottom_frame = ctk.CTkFrame(self, fg_color="transparent")
        bottom_frame.pack(fill="both", expand=True, padx=10, pady=5)

        tabla_frame = ctk.CTkScrollableFrame(bottom_frame, width=620)
        tabla_frame.pack(side="left", fill="y", padx=(0, 5))
        
        # --- COLUMNAS CON DISTANCIA UNIFORME ---
        for col in range(7):
            tabla_frame.grid_columnconfigure(col, weight=1, uniform="columnas_tabla")

        # --- NOMBRES DE COLUMNA ACTUALIZADOS ---
        ctk.CTkLabel(tabla_frame, text="Tamiz", font=ctk.CTkFont(weight="bold")).grid(row=0, column=0, padx=5, pady=5)
        ctk.CTkLabel(tabla_frame, text="Abert.\n(mm)", font=ctk.CTkFont(weight="bold")).grid(row=0, column=1, padx=5, pady=5)
        ctk.CTkLabel(tabla_frame, text="Peso", font=ctk.CTkFont(weight="bold")).grid(row=0, column=2, padx=5, pady=5)
        ctk.CTkLabel(tabla_frame, text="Peso\nCorregido (g)", font=ctk.CTkFont(weight="bold")).grid(row=0, column=3, padx=5, pady=5)
        ctk.CTkLabel(tabla_frame, text="% Ret.\nInd.", font=ctk.CTkFont(weight="bold")).grid(row=0, column=4, padx=5, pady=5)
        ctk.CTkLabel(tabla_frame, text="% Ret.\nAcum.", font=ctk.CTkFont(weight="bold")).grid(row=0, column=5, padx=5, pady=5)
        ctk.CTkLabel(tabla_frame, text="% Pasante", font=ctk.CTkFont(weight="bold")).grid(row=0, column=6, padx=5, pady=5)

        fila_actual = 1

        ctk.CTkLabel(tabla_frame, text="TAMICES GRUESOS (Gravas)", fg_color="#1f538d", text_color="white", font=ctk.CTkFont(weight="bold")).grid(row=fila_actual, column=0, columnspan=7, sticky="ew", pady=(5,0))
        fila_actual += 1

        for i in range(9):
            self.crear_fila_tabla(tabla_frame, i, fila_actual)
            fila_actual += 1

        ctk.CTkLabel(tabla_frame, text="TAMICES FINOS (Arenas y Finos)", fg_color="#8b0000", text_color="white", font=ctk.CTkFont(weight="bold")).grid(row=fila_actual, column=0, columnspan=7, sticky="ew", pady=(10,0))
        fila_actual += 1

        for i in range(9, 18):
            self.crear_fila_tabla(tabla_frame, i, fila_actual)
            fila_actual += 1

        ctk.CTkLabel(tabla_frame, text="Total muestra:", font=ctk.CTkFont(weight="bold")).grid(row=fila_actual, column=0, columnspan=2, sticky="e", pady=10)
        self.label_total = ctk.CTkLabel(tabla_frame, text="0.00 g", font=ctk.CTkFont(weight="bold"))
        self.label_total.grid(row=fila_actual, column=2, columnspan=3, sticky="w", padx=5)

        self.grafico_frame = ctk.CTkFrame(bottom_frame)
        self.grafico_frame.pack(side="right", fill="both", expand=True, padx=(5, 0))
        ctk.CTkLabel(self.grafico_frame, text="CURVA GRANULOMÉTRICA", font=ctk.CTkFont(weight="bold")).pack(pady=5)
        
        plt.style.use('dark_background')
        self.fig, self.ax = plt.subplots(figsize=(5, 4), dpi=100)
        self.fig.patch.set_facecolor('#2b2b2b')
        self.ax.set_facecolor('#2b2b2b')
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.grafico_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
        
        self.dibujar_grafico_vacio()

    def dibujar_grafico_vacio(self):
        self.ax.clear()
        if hasattr(self, 'ax2'):
            self.ax2.remove()
            del self.ax2
        self.ax.set_xscale('log')
        self.ax.set_xlim(100, 0.01)
        self.ax.set_ylim(0, 100)
        self.ax.grid(True, which="both", ls="--", alpha=0.5)
        self.ax.set_xlabel("Abertura (mm)")
        self.ax.set_ylabel("% Pasante")
        self.canvas.draw()

    def limpiar(self):
        for g, f, ri, ra, p, t in zip(self.entradas_peso_gruesos, self.entradas_peso_finos,
                                      self.entradas_ret_ind, self.entradas_ret_acum, 
                                      self.entradas_pasante, self.tamices):
            g.delete(0, 'end')
            f.delete(0, 'end')
            ri.delete(0, 'end')
            ra.delete(0, 'end')
            p.delete(0, 'end')
            val_pasante = "0.00" if t[0] == "Fondo" else "100.00"
            p.insert(0, val_pasante)
            
        self.label_total.configure(text="0.00 g")
        self.dibujar_grafico_vacio()

    def crear_fila_tabla(self, master, index, fila):
        nombre, abertura = self.tamices[index]
        
        # --- ANCHO 60 EN ETIQUETAS ---
        ctk.CTkLabel(master, text=nombre, width=60).grid(row=fila, column=0, padx=2, pady=2)
        ctk.CTkLabel(master, text=str(abertura), width=60).grid(row=fila, column=1, padx=2, pady=2)
        
        ep_gruesos = ctk.CTkEntry(master, width=60); ep_gruesos.grid(row=fila, column=2, padx=2, pady=2); ep_gruesos.insert(0, "")
        ep_finos = ctk.CTkEntry(master, width=60); ep_finos.grid(row=fila, column=3, padx=2, pady=2); ep_finos.insert(0, "")
        ei = ctk.CTkEntry(master, width=60); ei.grid(row=fila, column=4, padx=2, pady=2); ei.insert(0, "")
        ea = ctk.CTkEntry(master, width=60); ea.grid(row=fila, column=5, padx=2, pady=2); ea.insert(0, "")
        
        val_pasante = "0.00" if nombre == "Fondo" else "100.00"
        epa = ctk.CTkEntry(master, width=60); epa.grid(row=fila, column=6, padx=2, pady=2); epa.insert(0, val_pasante)
        
        # --- SE ELIMINÓ EL EVENTO KEYRELEASE PARA EVITAR EL LAG ---
        
        self.entradas_peso_gruesos.append(ep_gruesos)
        self.entradas_peso_finos.append(ep_finos)
        self.entradas_ret_ind.append(ei)
        self.entradas_ret_acum.append(ea)
        self.entradas_pasante.append(epa)

    def generar_curva(self, event=None):
        try:
            pesos_g = [float(e.get() or 0) for e in self.entradas_peso_gruesos]
            pesos_f = [float(e.get() or 0) for e in self.entradas_peso_finos]
            pesos = [g + f for g, f in zip(pesos_g, pesos_f)]
            total_peso = sum(pesos)
            
            # MODO 1: CÁLCULO DESDE PESOS 
            if total_peso > 0:
                self.label_total.configure(text=f"{total_peso:.2f} g")
                acumulado = 0.0
                for i in range(len(pesos)):
                    peso_i = pesos[i]
                    acumulado += peso_i
                    pct_ind = (peso_i / total_peso) * 100
                    pct_acum = (acumulado / total_peso) * 100
                    pasante = max(0.0, 100.0 - pct_acum)
                    
                    self.entradas_ret_ind[i].delete(0, 'end'); self.entradas_ret_ind[i].insert(0, f"{pct_ind:.2f}")
                    self.entradas_ret_acum[i].delete(0, 'end'); self.entradas_ret_acum[i].insert(0, f"{pct_acum:.2f}")
                    self.entradas_pasante[i].delete(0, 'end'); self.entradas_pasante[i].insert(0, f"{pasante:.2f}")
            
            # MODO 2: CÁLCULO DESDE PORCENTAJES RELLENADOS MANUALMENTE
            else:
                self.label_total.configure(text="0.00 g (Modo Porcentajes)")
                acumulado = 0.0
                
                for i in range(len(self.tamices)):
                    try: v_ind = float(self.entradas_ret_ind[i].get() or 0)
                    except ValueError: v_ind = 0.0
                    try: v_acu = float(self.entradas_ret_acum[i].get() or 0)
                    except ValueError: v_acu = 0.0
                    try: v_pas = float(self.entradas_pasante[i].get() or 0)
                    except ValueError: v_pas = 0.0
                    
                    if v_ind > 0:
                        pct_ind = v_ind
                        pct_acum = min(100.0, acumulado + pct_ind)
                        pasante = max(0.0, 100.0 - pct_acum)
                    elif v_acu > acumulado:
                        pct_acum = v_acu
                        pasante = max(0.0, min(100.0, 100.0 - pct_acum))
                        pct_ind = max(0.0, pct_acum - acumulado)
                    elif v_pas > 0 and v_pas < 100.0:
                        pasante = v_pas
                        pct_acum = max(0.0, min(100.0, 100.0 - pasante))
                        pct_ind = max(0.0, pct_acum - acumulado)
                    else:
                        pct_ind = 0.0
                        pct_acum = acumulado
                        pasante = max(0.0, 100.0 - pct_acum) if self.tamices[i][0] != "Fondo" else 0.0
                        
                    acumulado = pct_acum
                    self.entradas_ret_ind[i].delete(0, 'end'); self.entradas_ret_ind[i].insert(0, f"{pct_ind:.2f}")
                    self.entradas_ret_acum[i].delete(0, 'end'); self.entradas_ret_acum[i].insert(0, f"{pct_acum:.2f}")
                    self.entradas_pasante[i].delete(0, 'end'); self.entradas_pasante[i].insert(0, f"{pasante:.2f}")

            #  DIBUJAR LA GRÁFICA 
            aberturas_plot = []
            pasantes_plot = []
            nombres_plot = []

            for i in range(len(self.tamices)):
                if self.tamices[i][1] > 0:
                    val_pasante = self.entradas_pasante[i].get()
                    if val_pasante:
                        try:
                            pas = float(val_pasante)
                            pasantes_plot.append(pas)
                            aberturas_plot.append(self.tamices[i][1])
                            nombres_plot.append(self.tamices[i][0])
                        except ValueError: pass

            if pasantes_plot and (total_peso > 0 or any(float(self.entradas_pasante[i].get() or 0) != 100 for i in range(len(self.tamices)-1))):
                self.dibujar_grafico_vacio()
                self.ax.plot(aberturas_plot, pasantes_plot, marker='o', linestyle='-', color='#1f538d', linewidth=2, zorder=3)
                
                self.ax2 = self.ax.twiny()
                self.ax2.set_xscale('log')
                self.ax2.set_xlim(self.ax.get_xlim())
                self.ax2.set_xticks(aberturas_plot)
                self.ax2.set_xticklabels(nombres_plot, rotation=45, ha='left', fontsize=8, color='cyan')
                self.ax2.grid(False) 
                
                self.canvas.draw()
                
            self.copiar_pasantes_a_clasificacion(silent=True)
            
        except Exception as e:
            print("Error en generar_curva:", e)

    def copiar_pasantes_a_clasificacion(self, silent=False):
        try:
            p4 = float(self.entradas_pasante[8].get() or 0)
            p10 = float(self.entradas_pasante[9].get() or 0)
            p40 = float(self.entradas_pasante[12].get() or 0)
            p200 = float(self.entradas_pasante[16].get() or 0)

            aberturas = []
            pasantes = []
            for i in range(len(self.tamices)):
                if self.tamices[i][1] > 0:
                    val_p = self.entradas_pasante[i].get()
                    if val_p:
                        try:
                            pasantes.append(float(val_p))
                            aberturas.append(self.tamices[i][1])
                        except ValueError:
                            pass

            def interpolar(abs_list, pas_list, obj):
                for i in range(len(pas_list) - 1):
                    p1, p2 = pas_list[i], pas_list[i+1]
                    if (p1 >= obj >= p2) or (p1 <= obj <= p2):
                        if p1 == p2: return abs_list[i]
                        d1, d2 = abs_list[i], abs_list[i+1]
                        if d1 <= 0 or d2 <= 0: continue
                        log_d1, log_d2 = math.log10(d1), math.log10(d2)
                        log_dx = log_d1 + ((obj - p1) / (p2 - p1)) * (log_d2 - log_d1)
                        return 10**log_dx
                return None

            d60 = interpolar(aberturas, pasantes, 60)
            d30 = interpolar(aberturas, pasantes, 30)
            d10 = interpolar(aberturas, pasantes, 10)

            frame_clasif = self.controller.frames["ClasificacionSuelos"]
            for e in [frame_clasif.entry_p4, frame_clasif.entry_p10, frame_clasif.entry_p40, frame_clasif.entry_p200, frame_clasif.entry_d60, frame_clasif.entry_d30, frame_clasif.entry_d10]:
                e.delete(0, 'end')
            
            frame_clasif.entry_p4.insert(0, f"{max(0.0, p4):.2f}")
            frame_clasif.entry_p10.insert(0, f"{max(0.0, p10):.2f}")
            frame_clasif.entry_p40.insert(0, f"{max(0.0, p40):.2f}")
            frame_clasif.entry_p200.insert(0, f"{max(0.0, p200):.2f}")
            
            if d60 is not None: frame_clasif.entry_d60.insert(0, f"{d60:.4f}")
            if d30 is not None: frame_clasif.entry_d30.insert(0, f"{d30:.4f}")
            if d10 is not None: frame_clasif.entry_d10.insert(0, f"{d10:.4f}")
            
            frame_clasif.calcular_cu_cc()
            frame_clasif.clasificar(silent=True)
            
            if not silent:
                messagebox.showinfo("Éxito", "Porcentajes y diámetros enviados exitosamente.")
                
        except ValueError:
            if not silent: pass
class ClasificacionSuelos(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        top_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_frame.pack(fill="x", padx=20, pady=10)
        btn_volver = ctk.CTkButton(top_frame, text="← Menú", width=80, command=lambda: controller.show_frame("MenuPrincipal"))
        btn_volver.pack(side="left")
        lbl_titulo = ctk.CTkLabel(top_frame, text="CLASIFICACIÓN SUCS Y AASHTO", font=ctk.CTkFont(size=20, weight="bold"))
        lbl_titulo.pack(side="left", padx=20)

        bottom_frame = ctk.CTkFrame(self, fg_color="transparent")
        bottom_frame.pack(fill="both", expand=True, padx=20, pady=5)
        left_pane = ctk.CTkFrame(bottom_frame)
        left_pane.pack(side="left", fill="both", expand=True, padx=(0, 10))
        form_frame = ctk.CTkFrame(left_pane)
        form_frame.pack(pady=10, padx=10, fill="x")

        entries = [("% Pasante T. #4:", 0, 0), ("% Pasante T. #10:", 0, 2), ("% Pasante T. #40:", 1, 0),
                   ("% Pasante T. #200:", 1, 2), ("Límite Líquido (LL):", 2, 0), ("Límite Plástico (LP):", 2, 2),
                   ("Índice Plástico (IP):", 3, 0), ("D60 (mm):", 3, 2), ("D30 (mm):", 4, 0), 
                   ("D10 (mm):", 4, 2), ("Coef. Uniformidad (Cu):", 5, 0), ("Coef. Curvatura (Cc):", 5, 2)]
        self.entries_obj = {}
        
        for text, r, c in entries:
            ctk.CTkLabel(form_frame, text=text).grid(row=r, column=c, padx=5, pady=5, sticky="e")
            entry = ctk.CTkEntry(form_frame, width=80)
            entry.grid(row=r, column=c+1, padx=5, pady=5)
            if "Coef" not in text and "D" not in text: entry.insert(0, "0")
            self.entries_obj[text] = entry

        self.entry_p4 = self.entries_obj["% Pasante T. #4:"]
        self.entry_p10 = self.entries_obj["% Pasante T. #10:"]
        self.entry_p40 = self.entries_obj["% Pasante T. #40:"]
        self.entry_p200 = self.entries_obj["% Pasante T. #200:"]
        self.entry_ll = self.entries_obj["Límite Líquido (LL):"]
        self.entry_lp = self.entries_obj["Límite Plástico (LP):"]
        self.entry_ip = self.entries_obj["Índice Plástico (IP):"]
        self.entry_d60 = self.entries_obj["D60 (mm):"]
        self.entry_d30 = self.entries_obj["D30 (mm):"]
        self.entry_d10 = self.entries_obj["D10 (mm):"]
        self.entry_cu = self.entries_obj["Coef. Uniformidad (Cu):"]
        self.entry_cc = self.entries_obj["Coef. Curvatura (Cc):"]

        self.entry_d60.bind("<KeyRelease>", self.calcular_cu_cc)
        self.entry_d30.bind("<KeyRelease>", self.calcular_cu_cc)
        self.entry_d10.bind("<KeyRelease>", self.calcular_cu_cc)

        btn_eval_frame = ctk.CTkFrame(left_pane, fg_color="transparent")
        btn_eval_frame.pack(pady=5)
        ctk.CTkButton(btn_eval_frame, text="Evaluar Clasificación", command=self.clasificar).grid(row=0, column=0, padx=5)
        
        # BOTÓN LIMPIAR EN CLASIFICACIÓN
        ctk.CTkButton(btn_eval_frame, text="Limpiar Datos", command=self.limpiar, fg_color="#8B0000", hover_color="#5C0000").grid(row=0, column=1, padx=5)

        self.txt_resultados = ctk.CTkTextbox(left_pane, height=220, width=420)
        self.txt_resultados.pack(pady=10, fill="both", expand=True)

        self.grafico_frame = ctk.CTkFrame(bottom_frame)
        self.grafico_frame.pack(side="right", fill="both", expand=True)
        ctk.CTkLabel(self.grafico_frame, text="CARTA DE PLASTICIDAD DE CASAGRANDE (PARA FINOS)", font=ctk.CTkFont(weight="bold")).pack(pady=5)
        
        plt.style.use('dark_background')
        self.fig, self.ax = plt.subplots(figsize=(5, 4), dpi=100)
        self.fig.patch.set_facecolor('#2b2b2b')
        self.ax.set_facecolor('#2b2b2b')
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.grafico_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
        
        self.dibujar_carta_base()

    def limpiar(self):
        for name, entry in self.entries_obj.items():
            entry.delete(0, 'end')
            # Reiniciar los valores por defecto a 0 en porcentajes y límites
            if "Coef" not in name and "D" not in name:
                entry.insert(0, "0")
        
        self.txt_resultados.delete("1.0", "end")
        self.dibujar_carta_base() # Borra el punto si había uno

    def calcular_cu_cc(self, event=None):
        d60_str = self.entry_d60.get()
        d30_str = self.entry_d30.get()
        d10_str = self.entry_d10.get()

        self.entry_cu.delete(0, 'end')
        self.entry_cc.delete(0, 'end')

        if d60_str and d30_str and d10_str:
            try:
                d60, d30, d10 = float(d60_str), float(d30_str), float(d10_str)
                if d10 > 0:
                    cu = d60 / d10
                    cc = (d30**2) / (d60 * d10)
                    self.entry_cu.insert(0, f"{cu:.2f}")
                    self.entry_cc.insert(0, f"{cc:.2f}")
            except ValueError:
                pass

    def dibujar_carta_base(self, max_x=100, max_y=60):
        self.ax.clear()
        lim_x, lim_y = max(100, max_x), max(60, max_y)
        self.ax.set_xlim(0, lim_x); self.ax.set_ylim(0, lim_y); self.ax.margins(0)
        self.ax.set_xlabel("LÍMITE LÍQUIDO (LL), %", fontweight='bold', fontsize=10)
        self.ax.set_ylabel("ÍNDICE DE PLASTICIDAD (IP), %", fontweight='bold', fontsize=10)
        self.ax.set_yticks([0, 4, 7, 10, 20, 30, 40, 50, 60])
        self.ax.grid(True, which='major', color='#555555', linestyle='-', linewidth=0.5, alpha=0.6)
        self.ax.grid(True, which='minor', color='#444444', linestyle='-', linewidth=0.2, alpha=0.4)
        self.ax.minorticks_on()
        
        self.ax.axhline(y=4, xmin=0, xmax=25.4795/lim_x, color='#ffcc00', linestyle=':', linewidth=1.5, alpha=0.6, zorder=4)
        self.ax.axhline(y=7, xmin=0, xmax=29.5890/lim_x, color='#ffcc00', linestyle=':', linewidth=1.5, alpha=0.6, zorder=4)
        
        poly_mh = patches.Polygon([[50, 0], [lim_x, 0], [lim_x, 0.73*(lim_x-20)], [50, 21.9]], closed=True, facecolor='#f4a582', alpha=0.8, zorder=1)
        self.ax.add_patch(poly_mh)
        poly_ch = patches.Polygon([[50, 21.9], [lim_x, 0.73*(lim_x-20)], [lim_x, 0.9*(lim_x-8)], [50, 37.8]], closed=True, facecolor='#7ca1cc', alpha=0.8, zorder=1)
        self.ax.add_patch(poly_ch)
        poly_cl = patches.Polygon([[15.7778, 7], [29.5890, 7], [50, 21.9], [50, 37.8]], closed=True, facecolor='#a6d0d6', alpha=0.8, zorder=1)
        self.ax.add_patch(poly_cl)
        poly_ml = patches.Polygon([[8, 0], [12.4444, 4], [25.4795, 4], [50, 21.9], [50, 0]], closed=True, facecolor='#fcd29f', alpha=0.8, zorder=1)
        self.ax.add_patch(poly_ml)
        poly_clml = patches.Polygon([[12.4444, 4], [15.7778, 7], [29.5890, 7], [25.4795, 4]], closed=True, facecolor='none', hatch='///', edgecolor='#222222', alpha=0.6, zorder=2)
        self.ax.add_patch(poly_clml)

        self.ax.plot([8, lim_x], [0, 0.9*(lim_x - 8)], color='#1a365d', linewidth=2.5, label='Línea U', zorder=5)
        self.ax.plot([20, lim_x], [0, 0.73*(lim_x - 20)], color='#002855', linewidth=2.5, label='Línea A', zorder=5)
        self.ax.axvline(x=50, color='#d62728', linestyle='--', linewidth=2, label='LL = 50', zorder=4)
        
        self.ax.text(36, 18, 'CL', fontsize=12, color='black', ha='center', va='center', weight='bold', zorder=6)
        self.ax.text(70, 42, 'CH', fontsize=12, color='black', ha='center', va='center', weight='bold', zorder=6)
        self.ax.text(38, 5, 'ML / OL', fontsize=12, color='black', ha='center', va='center', weight='bold', zorder=6)
        self.ax.text(75, 15, 'MH / OH', fontsize=12, color='black', ha='center', va='center', weight='bold', zorder=6)
        self.ax.text(19, 5.5, 'CL-ML', fontsize=9, color='black', ha='center', va='center', weight='bold', zorder=6)
        
        self.ax.legend(loc='upper left', fontsize=8, facecolor='#2b2b2b', edgecolor='gray', labelcolor='white')
        self.canvas.draw()

    def clasificar(self, silent=False):
        try:
            p4, p10, p40, p200, ll = [float(x.get()) for x in [self.entry_p4, self.entry_p10, self.entry_p40, self.entry_p200, self.entry_ll]]
            lp_str = self.entry_lp.get()
            
            if lp_str and float(lp_str) > 0:
                ip = ll - float(lp_str)
                self.entry_ip.delete(0, 'end'); self.entry_ip.insert(0, f"{ip:.2f}")
            else:
                ip = float(self.entry_ip.get()) if self.entry_ip.get() else 0.0

            cu = float(self.entry_cu.get()) if self.entry_cu.get() else None
            cc = float(self.entry_cc.get()) if self.entry_cc.get() else None

            if any(p > 100 for p in [p4, p10, p40, p200]):
                if not silent: messagebox.showwarning("Aviso", "Los pasantes no pueden ser > 100%.")
                return

            sucs_simbolo, sucs_descripcion = "", ""

            if p200 >= 50:
                if ip >= 4 and ip <= 7 and ip >= 0.73*(ll-20):
                    sucs_simbolo, sucs_descripcion = "CL-ML", "Arcilla limosa de baja plasticidad"
                elif ip > 0.73*(ll-20) and ip >= 4:
                    sucs_simbolo, sucs_descripcion = ("CH", "Arcilla alta plasticidad") if ll >= 50 else ("CL", "Arcilla baja plasticidad")
                else:
                    sucs_simbolo, sucs_descripcion = ("MH", "Limo alta plasticidad") if ll >= 50 else ("ML", "Limo baja plasticidad")
            else:
                grava, arena = 100.0 - p4, p4 - p200
                if ip >= 4 and ip <= 7 and ip >= 0.73*(ll-20):
                    tipo_finos = "CL-ML"
                elif ip > 0.73*(ll-20) and ip >= 4:
                    tipo_finos = "CL/CH"
                else:
                    tipo_finos = "ML/MH"
                
                if p200 < 12 and (cu is None or cc is None):
                    sucs_simbolo, sucs_descripcion = "Incompleto", "Requiere Cu y Cc (Ingresa D60, D30 y D10)"
                else:
                    bg = (cu >= 4.0 and 1.0 <= cc <= 3.0) if cu and cc else False
                    if grava > arena:
                        if p200 < 5:
                            sucs_simbolo, sucs_descripcion = ("GW", "Grava bien gradada") if bg else ("GP", "Grava mal gradada")
                        elif 5 <= p200 <= 12:
                            sucs_simbolo, sucs_descripcion = ("GW-GM" if tipo_finos=="ML/MH" else "GW-GC") if bg else ("GP-GM" if tipo_finos=="ML/MH" else "GP-GC"), "Grava doble símbolo"
                        else:
                            sucs_simbolo, sucs_descripcion = "GM" if tipo_finos=="ML/MH" else ("GC" if tipo_finos=="CL/CH" else "GC-GM"), "Grava arcillosa/limosa"
                    else:
                        bg = (cu >= 6.0 and 1.0 <= cc <= 3.0) if cu and cc else False
                        if p200 < 5:
                            sucs_simbolo, sucs_descripcion = ("SW", "Arena bien gradada") if bg else ("SP", "Arena mal gradada")
                        elif 5 <= p200 <= 12:
                            sucs_simbolo, sucs_descripcion = ("SW-SM" if tipo_finos=="ML/MH" else "SW-SC") if bg else ("SP-SM" if tipo_finos=="ML/MH" else "SP-SC"), "Arena doble símbolo"
                        else:
                            sucs_simbolo, sucs_descripcion = "SM" if tipo_finos=="ML/MH" else ("SC" if tipo_finos=="CL/CH" else "SC-SM"), "Arena arcillosa/limosa"

            aashto, gi = "", 0
            if p200 <= 35:
                if p10 <= 50 and p40 <= 30 and p200 <= 15 and ip <= 6: aashto = "A-1-a"
                elif p40 <= 50 and p200 <= 25 and ip <= 6: aashto = "A-1-b"
                elif p40 >= 51 and p200 <= 10 and ip <= 0: aashto = "A-3"
                else:
                    if ll <= 40: aashto = "A-2-4" if ip <= 10 else "A-2-6"
                    else: aashto = "A-2-5" if ip <= 10 else "A-2-7"
            else:
                if ll <= 40: aashto = "A-4" if ip <= 10 else "A-6"
                else: aashto = "A-5" if ip <= 10 else ("A-7-5" if ip <= (ll-30) else "A-7-6")

            if aashto in ["A-2-6", "A-2-7"]:
                gi = max(0, round(0.01 * (p200 - 15) * (ip - 10)))
            elif aashto not in ["A-1-a", "A-1-b", "A-3", "A-2-4", "A-2-5"]:
                gi = max(0, round((p200 - 35) * (0.2 + 0.005 * (ll - 40)) + 0.01 * (p200 - 15) * (ip - 10)))

            res = f"--- SISTEMA UNIFICADO DE CLASIFICACIÓN DE SUELOS (SUCS) ---\n"
            res += f"Símbolo: {sucs_simbolo}\n"
            res += f"Descripción: {sucs_descripcion}\n\n"
            res += f"--- SISTEMA AASHTO ---\n"
            res += f"Clasificación: {aashto} ({gi})\n"
            
            self.txt_resultados.delete("1.0", "end")
            self.txt_resultados.insert("1.0", res)

            self.dibujar_carta_base()
            if p200 >= 50 or (p200 > 12 and 'M' in sucs_simbolo or 'C' in sucs_simbolo):
                self.ax.plot(ll, ip, marker='o', color='yellow', markersize=8, markeredgecolor='black', zorder=10)
                self.canvas.draw()
                
        except ValueError:
            if not silent: messagebox.showerror("Error", "Por favor ingresa valores numéricos en todos los campos requeridos.")

class LimitesAtterberg(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        top_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_frame.pack(fill="x", padx=20, pady=10)
        btn_volver = ctk.CTkButton(top_frame, text="← Menú", width=80, command=lambda: controller.show_frame("MenuPrincipal"))
        btn_volver.pack(side="left")
        lbl_titulo = ctk.CTkLabel(top_frame, text="LÍMITES DE ATTERBERG (DIAGRAMA DE FLUIDEZ INCLUIDO)", font=ctk.CTkFont(size=20, weight="bold"))
        lbl_titulo.pack(side="left", padx=20)

        self.var_np = ctk.BooleanVar(value=False)
        self.chk_np = ctk.CTkCheckBox(self, text="Suelo No Plástico (NP)", variable=self.var_np, command=self.toggle_np)
        self.chk_np.pack(pady=5, padx=20, anchor="w")

        bottom_main_frame = ctk.CTkFrame(self, fg_color="transparent")
        bottom_main_frame.pack(fill="both", expand=True, padx=20, pady=5)

        left_pane = ctk.CTkFrame(bottom_main_frame, width=540)
        left_pane.pack(side="left", fill="both", expand=False, padx=(0, 10))

        content_frame = ctk.CTkScrollableFrame(left_pane, width=510, height=430)
        content_frame.pack(fill="both", expand=True, padx=5, pady=5)

        lbl_ll = ctk.CTkLabel(content_frame, text="Límite Líquido (Ensayo de Casagrande)", font=ctk.CTkFont(size=14, weight="bold"))
        lbl_ll.pack(anchor="w", pady=(10, 5))
        self.ll_rows_frame = ctk.CTkFrame(content_frame)
        self.ll_rows_frame.pack(fill="x", pady=5)
        headers_ll = ["Prueba", "N° Golpes", "M. Húmeda+C (g)", "M. Seca+C (g)", "M. Cápsula (g)"]
        for col_idx, text in enumerate(headers_ll): ctk.CTkLabel(self.ll_rows_frame, text=text, font=ctk.CTkFont(size=11, weight="bold")).grid(row=0, column=col_idx, padx=5, pady=5)

        self.ll_entries = []
        for i in range(4):
            r = {}
            ctk.CTkLabel(self.ll_rows_frame, text=f"Prueba {i+1}").grid(row=i+1, column=0, padx=5, pady=3)
            r["golpes"] = ctk.CTkEntry(self.ll_rows_frame, width=65)
            r["golpes"].grid(row=i+1, column=1, padx=3, pady=3)
            r["m_hum"] = ctk.CTkEntry(self.ll_rows_frame, width=95)
            r["m_hum"].grid(row=i+1, column=2, padx=3, pady=3)
            r["m_sec"] = ctk.CTkEntry(self.ll_rows_frame, width=95)
            r["m_sec"].grid(row=i+1, column=3, padx=3, pady=3)
            r["m_frasco"] = ctk.CTkEntry(self.ll_rows_frame, width=95)
            r["m_frasco"].grid(row=i+1, column=4, padx=3, pady=3)
            self.ll_entries.append(r)
            
        self.restaurar_golpes_default()

        lbl_lp = ctk.CTkLabel(content_frame, text="Límite Plástico", font=ctk.CTkFont(size=14, weight="bold"))
        lbl_lp.pack(anchor="w", pady=(15, 5))
        self.lp_rows_frame = ctk.CTkFrame(content_frame)
        self.lp_rows_frame.pack(fill="x", pady=5)
        headers_lp = ["Prueba", "M. Húmeda+C (g)", "M. Seca+C (g)", "M. Cápsula (g)"]
        for col_idx, text in enumerate(headers_lp): ctk.CTkLabel(self.lp_rows_frame, text=text, font=ctk.CTkFont(size=11, weight="bold")).grid(row=0, column=col_idx, padx=10, pady=5)

        self.lp_entries = []
        for i in range(2):
            r = {}
            ctk.CTkLabel(self.lp_rows_frame, text=f"Prueba {i+1}").grid(row=i+1, column=0, padx=10, pady=3)
            r["m_hum"] = ctk.CTkEntry(self.lp_rows_frame, width=100); r["m_hum"].grid(row=i+1, column=1, padx=5, pady=3)
            r["m_sec"] = ctk.CTkEntry(self.lp_rows_frame, width=100); r["m_sec"].grid(row=i+1, column=2, padx=5, pady=3)
            r["m_frasco"] = ctk.CTkEntry(self.lp_rows_frame, width=100); r["m_frasco"].grid(row=i+1, column=3, padx=5, pady=3)
            self.lp_entries.append(r)

        lbl_lc = ctk.CTkLabel(content_frame, text="Límite de Contracción", font=ctk.CTkFont(size=14, weight="bold"))
        lbl_lc.pack(anchor="w", pady=(15, 5))
        self.lc_rows_frame = ctk.CTkFrame(content_frame)
        self.lc_rows_frame.pack(fill="x", pady=5)
        headers_lc = ["V.Cáp (cm³)", "M.Hum+C (g)", "M.Sec+C (g)", "M.Cáp (g)", "V.Seco (cm³)"]
        for col_idx, text in enumerate(headers_lc): ctk.CTkLabel(self.lc_rows_frame, text=text, font=ctk.CTkFont(size=10, weight="bold")).grid(row=0, column=col_idx, padx=4, pady=5)

        self.lc_entries = {}
        keys = ["vh", "mhc", "msc", "mc", "vs"]
        for i, k in enumerate(keys):
            self.lc_entries[k] = ctk.CTkEntry(self.lc_rows_frame, width=75)
            self.lc_entries[k].grid(row=1, column=i, padx=3, pady=3)

        btn_frame = ctk.CTkFrame(left_pane, fg_color="transparent")
        btn_frame.pack(pady=5)
        self.btn_calc = ctk.CTkButton(btn_frame, text="Calcular e Interpolar", command=self.calcular_limites, width=150)
        self.btn_calc.grid(row=0, column=0, padx=5)
        self.btn_copiar = ctk.CTkButton(btn_frame, text="Copiar a Clasificación", command=self.copiar_a_clasificacion, width=150, state="disabled")
        self.btn_copiar.grid(row=0, column=1, padx=5)
        
        #Limpiar en limites
        self.btn_limpiar = ctk.CTkButton(btn_frame, text="Limpiar Datos", command=self.limpiar, width=150, fg_color="#8B0000", hover_color="#5C0000")
        self.btn_limpiar.grid(row=0, column=2, padx=5)

        self.res_frame = ctk.CTkFrame(left_pane)
        self.res_frame.pack(fill="x", padx=10, pady=5)
        self.lbl_ll_res = ctk.CTkLabel(self.res_frame, text="LL: --", font=ctk.CTkFont(size=12, weight="bold")); self.lbl_ll_res.grid(row=0, column=0, padx=10, pady=5)
        self.lbl_lp_res = ctk.CTkLabel(self.res_frame, text="LP: --", font=ctk.CTkFont(size=12, weight="bold")); self.lbl_lp_res.grid(row=0, column=1, padx=10, pady=5)
        self.lbl_ip_res = ctk.CTkLabel(self.res_frame, text="IP: --", font=ctk.CTkFont(size=12, weight="bold")); self.lbl_ip_res.grid(row=0, column=2, padx=10, pady=5)
        self.lbl_lc_res = ctk.CTkLabel(self.res_frame, text="LC: --", font=ctk.CTkFont(size=12, weight="bold")); self.lbl_lc_res.grid(row=0, column=3, padx=10, pady=5)

        self.grafico_frame = ctk.CTkFrame(bottom_main_frame)
        self.grafico_frame.pack(side="right", fill="both", expand=True)
        ctk.CTkLabel(self.grafico_frame, text="DIAGRAMA DE FLUIDEZ (CURVA DE CALIBRACIÓN)", font=ctk.CTkFont(weight="bold")).pack(pady=5)

        plt.style.use('dark_background')
        self.fig, self.ax = plt.subplots(figsize=(5, 4), dpi=100)
        self.fig.patch.set_facecolor('#2b2b2b')
        self.ax.set_facecolor('#2b2b2b')
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.grafico_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

        self.dibujar_diagrama_base()
        self.ll_final = self.lp_final = self.ip_final = self.lc_final = None

    def restaurar_golpes_default(self):
        default_golpes = ["34", "27", "21", "15"]
        for i, val in enumerate(default_golpes):
            self.ll_entries[i]["golpes"].delete(0, 'end')
            self.ll_entries[i]["golpes"].insert(0, val)

    def limpiar(self):
        self.var_np.set(False)
        self.toggle_np()
        
        for row in self.ll_entries:
            for key in ["golpes", "m_hum", "m_sec", "m_frasco"]:
                row[key].delete(0, 'end')
        self.restaurar_golpes_default()

        for row in self.lp_entries:
            for key in ["m_hum", "m_sec", "m_frasco"]:
                row[key].delete(0, 'end')

        for key in ["vh", "mhc", "msc", "mc", "vs"]:
            self.lc_entries[key].delete(0, 'end')

        self.lbl_ll_res.configure(text="LL: --")
        self.lbl_lp_res.configure(text="LP: --")
        self.lbl_ip_res.configure(text="IP: --")
        self.lbl_lc_res.configure(text="LC: --")
        self.btn_copiar.configure(state="disabled")
        
        self.ll_final = self.lp_final = self.ip_final = self.lc_final = None
        self.dibujar_diagrama_base()

    def dibujar_diagrama_base(self):
        self.ax.clear()
        self.ax.set_xscale('log')
        self.ax.set_xlim(10, 50)
        self.ax.xaxis.set_major_formatter(ticker.ScalarFormatter())
        self.ax.xaxis.set_minor_formatter(ticker.ScalarFormatter())
        self.ax.set_xlabel("Número de Golpes (N)")
        self.ax.set_ylabel("Contenido de Humedad (%)")
        self.ax.grid(True, which="both", ls="--", alpha=0.4)
        self.canvas.draw()

    def toggle_np(self):
        state = "disabled" if self.var_np.get() else "normal"
        for row in self.ll_entries + self.lp_entries:
            for k in row: row[k].configure(state=state)
        for k in self.lc_entries: self.lc_entries[k].configure(state=state)

    def calcular_limites(self):
        if self.var_np.get():
            self.ll_final = self.lp_final = self.ip_final = self.lc_final = "NP"
            self.lbl_ll_res.configure(text="LL: NP"); self.lbl_lp_res.configure(text="LP: NP")
            self.lbl_ip_res.configure(text="IP: NP"); self.lbl_lc_res.configure(text="LC: NP")
            self.btn_copiar.configure(state="normal")
            self.dibujar_diagrama_base()
            return

        try:
            golpes_lista, humedades_ll = [], []
            for row in self.ll_entries:
                g, h, s, f = row["golpes"].get(), row["m_hum"].get(), row["m_sec"].get(), row["m_frasco"].get()
                if g and h and s and f:
                    mw, ms = float(h) - float(s), float(s) - float(f)
                    if ms > 0:
                        golpes_lista.append(float(g))
                        humedades_ll.append((mw / ms) * 100)

            if len(golpes_lista) >= 2:
                x = [math.log10(n) for n in golpes_lista if n > 0]
                n_pts = len(x)
                sum_x, sum_y = sum(x), sum(humedades_ll)
                sum_xx = sum(xi**2 for xi in x)
                sum_xy = sum(xi*yi for xi, yi in zip(x, humedades_ll))
                den = (n_pts * sum_xx - sum_x**2)
                m = 0 if den == 0 else (n_pts * sum_xy - sum_x * sum_y) / den
                b = sum_y / n_pts if den == 0 else (sum_y - m * sum_x) / n_pts
                self.ll_final = m * math.log10(25) + b
                self.lbl_ll_res.configure(text=f"LL: {self.ll_final:.2f} %")
                
                self.ax.clear()
                self.ax.set_xscale('log')
                self.ax.set_xlim(max(10, min(golpes_lista) - 5), max(50, max(golpes_lista) + 10))
                self.ax.xaxis.set_major_formatter(ticker.ScalarFormatter())
                self.ax.xaxis.set_minor_formatter(ticker.ScalarFormatter())
                self.ax.set_xlabel("Número de Golpes (N)")
                self.ax.set_ylabel("Contenido de Humedad (%)")
                self.ax.grid(True, which="both", ls="--", alpha=0.4)
                self.ax.scatter(golpes_lista, humedades_ll, color='cyan', edgecolors='white', s=60, zorder=5, label='Muestras Ensayo')
                x_vals = np.linspace(10, 60, 100)
                self.ax.plot(x_vals, m * np.log10(x_vals) + b, color='#1f538d', linewidth=2.5, label='Línea de Fluidez')
                self.ax.axvline(x=25, color='orange', linestyle=':', linewidth=1.5)
                self.ax.axhline(y=self.ll_final, color='orange', linestyle=':', linewidth=1.5)
                self.ax.plot(25, self.ll_final, marker='o', color='yellow', markersize=9, markeredgecolor='black', label=f'LL = {self.ll_final:.2f}% (25 golpes)')
                self.ax.legend(loc='upper right', fontsize=8)
                self.canvas.draw()

            humedades_lp = []
            for row in self.lp_entries:
                h, s, f = row["m_hum"].get(), row["m_sec"].get(), row["m_frasco"].get()
                if h and s and f:
                    ms = float(s) - float(f)
                    if ms > 0: humedades_lp.append(((float(h) - float(s)) / ms) * 100)
            if humedades_lp:
                self.lp_final = sum(humedades_lp) / len(humedades_lp)
                self.lbl_lp_res.configure(text=f"LP: {self.lp_final:.2f} %")
                if self.ll_final is not None:
                    self.ip_final = self.ll_final - self.lp_final
                    self.lbl_ip_res.configure(text=f"IP: {self.ip_final:.2f} %")

            vhs, mhcs, mscs, mcs, vss = [self.lc_entries[k].get() for k in ["vh", "mhc", "msc", "mc", "vs"]]
            if vhs and mhcs and mscs and mcs and vss:
                ms = float(mscs) - float(mcs)
                if ms > 0:
                    winic = ((float(mhcs) - float(mscs)) / ms) * 100
                    self.lc_final = winic - (((float(vhs) - float(vss)) * 1.0) / ms) * 100
                    self.lbl_lc_res.configure(text=f"LC: {self.lc_final:.2f} %")
            self.btn_copiar.configure(state="normal")
        except ValueError as e: messagebox.showerror("Error", f"Valores no numéricos.\n{e}")

    def copiar_a_clasificacion(self):
        if self.ll_final is not None and self.ip_final is not None:
            f = self.controller.frames["ClasificacionSuelos"]
            for e in [f.entry_ll, f.entry_lp, f.entry_ip]: e.delete(0, 'end')
            if self.ll_final == "NP":
                for e in [f.entry_ll, f.entry_lp, f.entry_ip]: e.insert(0, "0")
            else:
                f.entry_ll.insert(0, f"{self.ll_final:.2f}")
                f.entry_lp.insert(0, f"{self.lp_final:.2f}")
                f.entry_ip.insert(0, f"{self.ip_final:.2f}")
            messagebox.showinfo("Éxito", "Resultados transferidos.")

class Compactacion(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        top_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_frame.pack(fill="x", padx=20, pady=10)
        btn_volver = ctk.CTkButton(top_frame, text="← Menú", width=80, command=lambda: controller.show_frame("MenuPrincipal"))
        btn_volver.pack(side="left")
        lbl_titulo = ctk.CTkLabel(top_frame, text="ENSAYO DE COMPACTACIÓN (PROCTOR)", font=ctk.CTkFont(size=20, weight="bold"))
        lbl_titulo.pack(side="left", padx=20)

        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=5)

        left_pane = ctk.CTkFrame(main_frame, width=540)
        left_pane.pack(side="left", fill="y", expand=False, padx=(0, 10))

        gen_frame = ctk.CTkFrame(left_pane)
        gen_frame.pack(fill="x", padx=10, pady=10)
        ctk.CTkLabel(gen_frame, text="Volumen del Molde (cm³):").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_vol_molde = ctk.CTkEntry(gen_frame, width=100)
        self.entry_vol_molde.grid(row=0, column=1, padx=5, pady=5)
        
        ctk.CTkLabel(gen_frame, text="Peso del Molde (g):").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_peso_molde = ctk.CTkEntry(gen_frame, width=100)
        self.entry_peso_molde.grid(row=1, column=1, padx=5, pady=5)

        ctk.CTkLabel(left_pane, text="Datos de Laboratorio por Punto", font=ctk.CTkFont(weight="bold")).pack(pady=(10, 0))
        pts_frame = ctk.CTkFrame(left_pane)
        pts_frame.pack(fill="x", padx=10, pady=5)

        headers = ["Punto", "Molde + S.Húmedo (g)", "Tarro (g)", "Tarro + S.Húmedo (g)", "Tarro + S.Seco (g)"]
        for col_idx, text in enumerate(headers):
            ctk.CTkLabel(pts_frame, text=text, font=ctk.CTkFont(size=11, weight="bold")).grid(row=0, column=col_idx, padx=2, pady=5)

        self.proc_entries = []
        for i in range(5):
            r = {}
            ctk.CTkLabel(pts_frame, text=f"{i+1}").grid(row=i+1, column=0, padx=5, pady=3)
            r["m_sh"] = ctk.CTkEntry(pts_frame, width=110); r["m_sh"].grid(row=i+1, column=1, padx=3, pady=3)
            r["tarro"] = ctk.CTkEntry(pts_frame, width=70); r["tarro"].grid(row=i+1, column=2, padx=3, pady=3)
            r["t_sh"] = ctk.CTkEntry(pts_frame, width=110); r["t_sh"].grid(row=i+1, column=3, padx=3, pady=3)
            r["t_ss"] = ctk.CTkEntry(pts_frame, width=110); r["t_ss"].grid(row=i+1, column=4, padx=3, pady=3)
            self.proc_entries.append(r)
            
        btn_frame = ctk.CTkFrame(left_pane, fg_color="transparent")
        btn_frame.pack(pady=15)
        ctk.CTkButton(btn_frame, text="Calcular y Graficar", command=self.calcular_proctor).grid(row=0, column=0, padx=5)
        
        # BOTÓN LIMPIAR EN COMPACTACIÓN
        ctk.CTkButton(btn_frame, text="Limpiar Datos", command=self.limpiar, fg_color="#8B0000", hover_color="#5C0000").grid(row=0, column=1, padx=5)

        self.res_frame = ctk.CTkFrame(left_pane)
        self.res_frame.pack(fill="x", padx=10, pady=5)
        self.lbl_mds = ctk.CTkLabel(self.res_frame, text="MDS (Máx. Densidad Seca): -- g/cm³", font=ctk.CTkFont(size=13, weight="bold"))
        self.lbl_mds.pack(pady=5)
        self.lbl_och = ctk.CTkLabel(self.res_frame, text="OCH (Humedad Óptima): -- %", font=ctk.CTkFont(size=13, weight="bold"))
        self.lbl_och.pack(pady=5)

        self.grafico_frame = ctk.CTkFrame(main_frame)
        self.grafico_frame.pack(side="right", fill="both", expand=True)
        ctk.CTkLabel(self.grafico_frame, text="CURVA DE COMPACTACIÓN", font=ctk.CTkFont(weight="bold")).pack(pady=5)
        
        plt.style.use('dark_background')
        self.fig, self.ax = plt.subplots(figsize=(5, 4), dpi=100)
        self.fig.patch.set_facecolor('#2b2b2b')
        self.ax.set_facecolor('#2b2b2b')
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.grafico_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
        self.dibujar_grid()

    def limpiar(self):
        self.entry_vol_molde.delete(0, 'end')
        self.entry_peso_molde.delete(0, 'end')
        
        for row in self.proc_entries:
            for key in ["m_sh", "tarro", "t_sh", "t_ss"]:
                row[key].delete(0, 'end')
                
        self.lbl_mds.configure(text="MDS (Máx. Densidad Seca): -- g/cm³")
        self.lbl_och.configure(text="OCH (Humedad Óptima): -- %")
        self.dibujar_grid()

    def dibujar_grid(self):
        self.ax.clear()
        self.ax.set_xlabel("Contenido de Humedad (%)")
        self.ax.set_ylabel("Densidad Seca (g/cm³)")
        self.ax.grid(True, which="both", ls="--", alpha=0.4)
        self.canvas.draw()

    def calcular_proctor(self):
        try:
            v_molde = float(self.entry_vol_molde.get())
            w_molde = float(self.entry_peso_molde.get())

            humedades = []
            densidades_secas = []

            for row in self.proc_entries:
                m_sh, t, t_sh, t_ss = row["m_sh"].get(), row["tarro"].get(), row["t_sh"].get(), row["t_ss"].get()
                if m_sh and t and t_sh and t_ss:
                    peso_suelo_humedo = float(m_sh) - w_molde
                    densidad_humeda = peso_suelo_humedo / v_molde
                    
                    peso_agua = float(t_sh) - float(t_ss)
                    peso_suelo_seco = float(t_ss) - float(t)
                    
                    if peso_suelo_seco > 0:
                        w_pct = (peso_agua / peso_suelo_seco) * 100
                        densidad_seca = densidad_humeda / (1 + (w_pct / 100))
                        
                        humedades.append(w_pct)
                        densidades_secas.append(densidad_seca)

            if len(humedades) < 3:
                return messagebox.showwarning("Aviso", "Se requieren al menos 3 puntos para trazar la parábola.")

            coefs = np.polyfit(humedades, densidades_secas, 2)
            a, b, c = coefs

            humedad_optima = -b / (2 * a)
            densidad_maxima = a * (humedad_optima**2) + b * humedad_optima + c

            self.lbl_mds.configure(text=f"MDS (Máx. Densidad Seca): {densidad_maxima:.3f} g/cm³")
            self.lbl_och.configure(text=f"OCH (Humedad Óptima): {humedad_optima:.2f} %")

            self.ax.clear()
            self.ax.set_xlabel("Contenido de Humedad (%)")
            self.ax.set_ylabel("Densidad Seca (g/cm³)")
            self.ax.grid(True, which="both", ls="--", alpha=0.4)

            x_vals = np.linspace(min(humedades) - 2, max(humedades) + 2, 100)
            y_vals = np.polyval(coefs, x_vals)
            self.ax.plot(x_vals, y_vals, color='#1f538d', linewidth=2.5, label='Curva Proctor')

            self.ax.scatter(humedades, densidades_secas, color='cyan', edgecolors='white', s=60, zorder=5, label='Puntos Lab')

            self.ax.axvline(x=humedad_optima, color='orange', linestyle=':', linewidth=1.5)
            self.ax.axhline(y=densidad_maxima, color='orange', linestyle=':', linewidth=1.5)
            self.ax.plot(humedad_optima, densidad_maxima, marker='o', color='yellow', markersize=9, markeredgecolor='black', label='MDS / OCH')

            self.ax.legend(loc='lower center', fontsize=8)
            self.canvas.draw()

        except ValueError:
            messagebox.showerror("Error", "Asegúrate de ingresar valores numéricos válidos en todos los campos.")

if __name__ == "__main__":
    try:
        app = SoftwareMecanicaSuelos()
        #Delete programa
        app.protocol("WM_DELETE_WINDOW", app.salir_programa) 
        
        app.mainloop()
        
    except Exception as e:
        print(f"Error: {e}")