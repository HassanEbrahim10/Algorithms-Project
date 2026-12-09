import random
import tkinter as tk
from tkinter import ttk
from point_coloring import colorPoints 
#====================================================
# Colors palette 
#====================================================
BG = "#f4f7fb"
PANEL = "#ffffff"
INK = "#14283f"
MUTED = "#667089"
GRID = "#c8d6e5"
ACCENT = "#2f6fed"
OK = "#1f9d6b"
BAD = "#d64545"
HOVER = "#9bb4d8"
#====================================================
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Point Coloring - Iterative Improvement")
        self.geometry("1000x640")
        self.minsize(820, 520)
        self.configure(bg=BG)
        self.cols = tk.IntVar(value=8)
        self.rows = tk.IntVar(value=6)
        self.count = tk.IntVar(value=18)
        self.points = set()            
        self.colors = {}              
        self.hover = None
        self._style()
        self._layout()
        self.random_points() 
#====================================================
# Create the GUI (UI) : 
#====================================================
    def _style(self):
        st = ttk.Style(self)
        st.theme_use("clam")
        st.configure("TFrame", background=PANEL)
        st.configure("TLabel", background=PANEL, foreground=INK,
                     font=("Segoe UI", 10))
        st.configure("Title.TLabel", font=("Segoe UI", 16, "bold"))
        st.configure("Muted.TLabel", foreground=MUTED)
        st.configure("Primary.TButton", background=ACCENT, foreground="white",
                     font=("Segoe UI", 10, "bold"), padding=10, borderwidth=0)
        st.map("Primary.TButton", background=[("active", "#2559c4")])
        st.configure("TButton", background="#e6ecf5", foreground=INK,
                     font=("Segoe UI", 10), padding=8, borderwidth=0)
        st.map("TButton", background=[("active", "#d5dfee")])
        st.configure("Horizontal.TScale", background=PANEL)
    def _layout(self):
        side = ttk.Frame(self, padding=20)
        side.pack(side="right", fill="y", padx=(0, 16), pady=16)
        ttk.Label(side, text="Point coloring", style="Title.TLabel").pack(anchor="w")
        ttk.Label(side, text="Balanced black / white on every\nrow and column",
                  style="Muted.TLabel").pack(anchor="w", pady=(2, 18))
        self._slider(side, "Columns", self.cols, 3, 14, self._resized)
        self._slider(side, "Rows", self.rows, 3, 10, self._resized)
        self._slider(side, "Random points", self.count, 1, 80, None)
        ttk.Button(side, text="Random", command=self.random_points).pack(fill="x", pady=(14, 6))
        ttk.Button(side, text="Solve", style="Primary.TButton",
                   command=self.solve).pack(fill="x", pady=6)
        ttk.Button(side, text="Clear colors", command=self.clear_colors).pack(fill="x", pady=6)
        ttk.Button(side, text="Clear all", command=self.clear_all).pack(fill="x", pady=6)
        ttk.Separator(side).pack(fill="x", pady=16)
        self.status = ttk.Label(side, text="", wraplength=210, font=("Segoe UI", 10, "bold"))
        self.status.pack(anchor="w")
        self.info = ttk.Label(side, text="", style="Muted.TLabel", wraplength=210)
        self.info.pack(anchor="w", pady=(4, 0))
        holder = tk.Frame(self, bg=BG)
        holder.pack(side="left", fill="both", expand=True, padx=16, pady=16)
        self.canvas = tk.Canvas(holder, bg=PANEL, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.draw())
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Motion>", self.on_move)
        self.canvas.bind("<Leave>", lambda e: self._set_hover(None))
    def _slider(self, parent, text, var, lo, hi, cb):
        row = ttk.Frame(parent)
        row.pack(fill="x", pady=4)
        ttk.Label(row, text=text).pack(side="left")
        val = ttk.Label(row, text=str(var.get()), style="Muted.TLabel")
        val.pack(side="right")
        def changed(_=None):
            var.set(int(round(float(var.get()))))
            val.config(text=str(var.get()))
            if cb:
                cb()
        ttk.Scale(parent, from_=lo, to=hi, variable=var,
                  command=changed).pack(fill="x")
#====================================================
# Geometry :
#====================================================
    def _geom(self):
        W, H = self.canvas.winfo_width(), self.canvas.winfo_height()
        pad_l, pad_t, pad_r, pad_b = 40, 40, 50, 30
        c, r = self.cols.get(), self.rows.get()
        step = min((W - pad_l - pad_r) / max(c - 1, 1),
                   (H - pad_t - pad_b) / max(r - 1, 1))
        step = max(step, 12)
        return pad_l, pad_t, step, c, r
    def _xy(self, gx, gy):
        ox, oy, s, _, _ = self._geom()
        return ox + gx * s, oy + gy * s
    def _nearest(self, px, py):
        ox, oy, s, c, r = self._geom()
        gx, gy = round((px - ox) / s), round((py - oy) / s)
        if 0 <= gx < c and 0 <= gy < r:
            x, y = self._xy(gx, gy)
            if (x - px) ** 2 + (y - py) ** 2 <= (s * 0.45) ** 2:
                return gx, gy
        return None
#====================================================    
# Events :
#====================================================
    def on_click(self, e):
        p = self._nearest(e.x, e.y)
        if p is None:
            return
        self.points.symmetric_difference_update({p})
        self.colors.clear()
        self.draw()
    def on_move(self, e):
        self._set_hover(self._nearest(e.x, e.y))
    def _set_hover(self, p):
        if p != self.hover:
            self.hover = p
            self.draw()
    def _resized(self):
        c, r = self.cols.get(), self.rows.get()
        self.points = {(x, y) for x, y in self.points if x < c and y < r}
        self.colors.clear()
        self.draw()
#====================================================
# Actions :
#====================================================
    def random_points(self):
        c, r = self.cols.get(), self.rows.get()
        k = min(self.count.get(), c * r)
        cells = [(x, y) for x in range(c) for y in range(r)]
        self.points = set(random.sample(cells, k))
        self.colors.clear()
        self.draw()
    def clear_colors(self):
        self.colors.clear()
        self.draw()
    def clear_all(self):
        self.points.clear()
        self.colors.clear()
        self.draw()
    def solve(self):
        pts = sorted(self.points)
        res = colorPoints(len(pts), pts)
        self.colors = dict(zip(pts, res))
        self.draw()
#====================================================
# Drawing
#====================================================
    def _diffs(self):
        rows, cols = {}, {}
        for (x, y), c in self.colors.items():
            v = 1 if c == "B" else -1
            cols[x] = cols.get(x, 0) + v
            rows[y] = rows.get(y, 0) + v
        return rows, cols
    def draw(self):
        cv = self.canvas
        cv.delete("all")
        ox, oy, s, c, r = self._geom()
        rad = min(s * 0.3, 15)
        for gx in range(c):
            x = ox + gx * s
            cv.create_line(x, oy, x, oy + (r - 1) * s, fill=GRID, width=2)
        for gy in range(r):
            y = oy + gy * s
            cv.create_line(ox, y, ox + (c - 1) * s, y, fill=GRID, width=2)
        if self.hover and self.hover not in self.points:
            x, y = self._xy(*self.hover)
            cv.create_oval(x - rad, y - rad, x + rad, y + rad,
                           outline=HOVER, width=2, dash=(3, 3))
        for p in self.points:
            x, y = self._xy(*p)
            col = self.colors.get(p)
            if col == "B":
                cv.create_oval(x - rad, y - rad, x + rad, y + rad,
                               fill=INK, outline=INK, width=2)
            elif col == "W":
                cv.create_oval(x - rad, y - rad, x + rad, y + rad,
                               fill="white", outline=INK, width=2.5)
            else:   
                cv.create_oval(x - rad, y - rad, x + rad, y + rad,
                               fill="#dfe6f1", outline="#9aa8bd", width=2)
        ok = True
        if self.colors:
            rows, cols = self._diffs()
            for gx, v in cols.items():
                ok &= self._badge(ox + gx * s, oy - 24, v)
            for gy, v in rows.items():
                ok &= self._badge(ox + (c - 1) * s + 30, oy + gy * s, v)
        self._update_status(ok)
    def _badge(self, x, y, v):
        good = abs(v) <= 1
        color = OK if good else BAD
        txt = f"{v:+d}" if v else "0"
        self.canvas.create_oval(x - 13, y - 13, x + 13, y + 13, fill=color, outline="")
        self.canvas.create_text(x, y, text=txt, fill="white",
                                font=("Segoe UI", 9, "bold"))
        return good
    def _update_status(self, ok):
        n = len(self.points)
        if not self.colors:
            self.status.config(text="Not colored yet", foreground=MUTED)
            self.info.config(text=f"{n} points. Click the grid to add or remove points, then press Solve.")
            return
        b = sum(1 for v in self.colors.values() if v == "B")
        if ok:
            self.status.config(text="Valid coloring", foreground=OK)
        else:
            self.status.config(text="Unbalanced line found", foreground=BAD)
        self.info.config(text=f"{n} points: {b} black, {n - b} white.\nBadges = black minus white per line.")
#====================================================
if __name__ == "__main__":
    App().mainloop() 
#====================================================