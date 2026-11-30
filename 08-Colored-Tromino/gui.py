import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from tiling import tileTromino

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')
PALETTE = {'Blue': '#438cf5', 'Green': '#35c99a', 'Yellow': '#f4c65d'}

class TrominoApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Colored Tromino Tiling | Divide & Conquer')
        self.geometry('1100x740')
        self.minsize(800, 600)
        self.configure(fg_color='#101622')
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.tiles = []
        self.count = 0
        self.job = None
        self.size = 8
        self.missing = (0, 0)
        self.bounds = (0, 0, 1)
        self.build_ui()
        self.prepare()

    def build_ui(self):
        
        side = ctk.CTkFrame(self, width=250, fg_color='#192233', corner_radius=0)
        side.grid(row=0, column=0, sticky='ns')
        side.grid_propagate(False)
        def label(text, **kw):
            ctk.CTkLabel(side, text=text, anchor='w', **kw).pack(fill='x', padx=22, pady=(8, 2))
        label('Colored Tromino Tiling', font=('Segoe UI', 23, 'bold'), text_color='#83b5ff')
        label('Divide & Conquer Approach', text_color='#a6b2c7')
        label('Value of n', font=('Segoe UI', 12, 'bold'))
        self.n = ctk.StringVar(value='3')
        ctk.CTkOptionMenu(side, values=['2','3','4','5','6'], variable=self.n, command=lambda _: self.change_size()).pack(fill='x', padx=22, pady=5)
        label('MISSING ROW / COLUMN')
        pair = ctk.CTkFrame(side, fg_color='transparent')
        pair.pack(fill='x', padx=22)
        self.row = ctk.StringVar(value='0'); self.col = ctk.StringVar(value='0')
        for var in (self.row, self.col):
            ctk.CTkEntry(pair, textvariable=var, width=90).pack(side='left', expand=True, fill='x', padx=2)
        label('Click a board cell to select it.', text_color='#a6b2c7', font=('Segoe UI', 11))
        ctk.CTkButton(side, text='Generate solution', command=self.generate, height=38).pack(fill='x', padx=22, pady=(16,6))
        ctk.CTkButton(side, text='Animate recursion', command=self.animate, height=38, fg_color='#276b58', hover_color='#31846d').pack(fill='x', padx=22, pady=5)
        for text, command in [('Pause / resume', self.toggle), ('Next tromino', self.step), ('Reset board', self.prepare)]:
            ctk.CTkButton(side, text=text, command=command, fg_color='#303d52').pack(fill='x', padx=22, pady=4)
        label('ANIMATION SPEED')
        self.speed = ctk.CTkSlider(side, from_=1, to=20); self.speed.set(10); self.speed.pack(fill='x', padx=22, pady=6)
        self.ids = ctk.BooleanVar(value=True)
        ctk.CTkSwitch(side, text='Show tile IDs', variable=self.ids, command=self.draw).pack(anchor='w', padx=22, pady=14)
        area = ctk.CTkFrame(self, fg_color='transparent')
        area.grid(row=0, column=1, sticky='nsew', padx=22, pady=20)
        area.grid_columnconfigure(0, weight=1); area.grid_rowconfigure(2, weight=1)
        ctk.CTkLabel(area, text='Explore the recursive solution', font=('Segoe UI', 26, 'bold'), anchor='w').grid(row=0,column=0,sticky='ew')
        self.stats = ctk.CTkLabel(area, text='', font=('Segoe UI', 14), text_color='#a6b2c7', anchor='w')
        self.stats.grid(row=1,column=0,sticky='ew',pady=(4,12))
        self.canvas = tk.Canvas(area, bg='#151e2d', highlightthickness=0)
        self.canvas.grid(row=2,column=0,sticky='nsew')
        self.canvas.bind('<Configure>', lambda _: self.draw())
        self.canvas.bind('<Button-1>', self.select_cell)
        legend = ctk.CTkFrame(area, fg_color='transparent'); legend.grid(row=3,column=0,sticky='ew',pady=10)
        for text, color in [('Central',PALETTE['Blue']),('Even block',PALETTE['Green']),('Odd block',PALETTE['Yellow']),('Missing','#ef7380')]:
            ctk.CTkLabel(legend,text='● '+text,text_color=color).pack(side='left',padx=10)
        self.progress = ctk.CTkProgressBar(area); self.progress.grid(row=4,column=0,sticky='ew'); self.progress.set(0)
        self.status = ctk.CTkLabel(area,text='',anchor='w',text_color='#a6b2c7'); self.status.grid(row=5,column=0,sticky='ew',pady=5)

    def stop(self):
        if self.job is not None:
            self.after_cancel(self.job); self.job = None

    def change_size(self):
        self.row.set('0'); self.col.set('0'); self.prepare()

    def prepare(self):
        try:
            n = int(self.n.get()); r = int(self.row.get()); c = int(self.col.get())
            tiles = tileTromino(n,r,c)
        except ValueError as exc:
            messagebox.showerror('Invalid input',str(exc)); return False
        self.stop(); self.size=2**n; self.missing=(r,c); self.tiles=tiles; self.count=0
        self.draw(); return True

    def generate(self):

        if self.prepare():
            self.count=len(self.tiles); self.draw()

    def animate(self):
        if self.prepare(): self.tick()

    def tick(self):

        self.job=None
        if self.count < len(self.tiles):
            self.count += 1; self.draw()

            if self.count < len(self.tiles):
                self.job=self.after(int(1000/self.speed.get()),self.tick)

    def toggle(self):

        if self.job is not None: self.stop()
        elif self.count < len(self.tiles): self.tick()

    def step(self):

        self.stop()

        if self.count < len(self.tiles): self.count+=1; self.draw()

    def select_cell(self,event):

        x,y,s=self.bounds

        c=int((event.x-x)//s); r=int((event.y-y)//s)

        if 0<=r<self.size and 0<=c<self.size:
            self.row.set(str(r)); self.col.set(str(c)); self.prepare()

    def draw(self):

        cv=self.canvas; cv.delete('all')
        w,h=cv.winfo_width(),cv.winfo_height()

        s=max(1,(min(w,h)-54)/self.size); x=(w-s*self.size)/2; y=(h-s*self.size)/2
        self.bounds=(x,y,s)
        occupied={}

        for t in self.tiles[:self.count]:
            for r,c in t.positions: occupied[r,c]=t

        for r in range(self.size):
            for c in range(self.size):

                t=occupied.get((r,c)); a=x+c*s; b=y+r*s
                color=PALETTE[t.color] if t else '#202c40'
                if (r,c)==self.missing: color='#4b2839'
                cv.create_rectangle(a,b,a+s,b+s,fill=color,outline='#35445b',width=1)
                if (r,c)==self.missing:
                    cv.create_text(a+s/2,b+s/2,text='×',fill='#ef7380',font=('Segoe UI',max(8,int(s*.5)),'bold'))

                elif t and self.ids.get() and s>=18:
                    cv.create_text(a+s/2,b+s/2,text=str(t.id),fill='#102033',font=('Segoe UI',max(7,int(s*.23)),'bold'))

                if t:
                    for dr,dc,coords in [(-1,0,(a,b,a+s,b)),(1,0,(a,b+s,a+s,b+s)),(0,-1,(a,b,a,b+s)),(0,1,(a+s,b,a+s,b+s))]:
                        if occupied.get((r+dr,c+dc)) is not t: cv.create_line(*coords,fill='#101622',width=2)
        if s>=12:
            for i in range(self.size):
                cv.create_text(x+(i+.5)*s,y-12,text=str(i),fill='#a6b2c7',font=('Segoe UI',9))
                cv.create_text(x-12,y+(i+.5)*s,text=str(i),fill='#a6b2c7',font=('Segoe UI',9))
        total=len(self.tiles)
        self.stats.configure(text=f'{self.size} × {self.size} board    |    {self.count} / {total} trominoes    |    3 colors')
        self.progress.set(self.count/total if total else 0)
        self.status.configure(text='Solution complete' if self.count==total and total else (f'Placement {self.count}: {self.tiles[self.count-1].color} tromino' if self.count else 'Ready — choose a cell or start the algorithm'))

if __name__=='__main__':
    TrominoApp().mainloop()
