import tkinter as tk
from tkinter import ttk
import pandas as pd
import io

# --- Hardcoded Database ---
# The entire phone database is embedded for portability.
phone_data_string = """Name,Benchmark,Ram,Storage,Camera,Battery,Price
Xiaomi Redmi 12 4/128,249400,4,128,63,35,139
Samsung Galaxy A05 6/128,225154,6,128,45,35,160
Samsung Galaxy A05s 6/128,260000,6,128,45,36,179
Xiaomi Redmi 12 4/256,249400,4,256,63,35,189
Xiaomi Redmi 13C 8/256,222000,8,256,63,37,200
Samsung Galaxy A15 4/128,420000,4,128,83,25,228
Honor X7b 4G 16/256,249150,16,256,76,95,249
Xiaomi Redmi Note 13 5G 8/256,338000,8,256,91,56,252
Samsung Galaxy A15 5G 8/128,442500,8,128,51,25,298
Honor X8b 4G 12/256,250000,16,512,52,75,329
POCO M6 Pro 8/256,420000,8,256,83,30,340
Vivo Y100 5G 8/128,420000,8,128,53,24,345
Vivo V30 Lite 8/256,450000,8,256,52,24,360
Realme 12 5G 8/256,435000,8,256,108,25,389
Realme C67 8/256,310000,8,256,52,25,399
Realme 12+ 5G 8/256,435000,8,256,110,25,459
Samsung Galaxy A25 5G 8/256,442500,8,256,52,25,498
Xiaomi Redmi Note 13 Pro 8/256,438000,8,256,133,56,499
Nothing Phone 2a 8/128,650000,8,128,122,50,499
Honor Magic6 Lite 12/256,450000,12,256,108,100,499
POCO X6 Pro 12/512,1300000,12,512,91,50,569
Oneplus Nord CE4 8/256,810000,8,256,122,50,589
Realme P1 Pro 8/256,585000,8,256,110,50,599
Xiaomi Redmi Note 13 Pro+ 5G 12/512,715000,12,512,133,56,659
Vivo V30 5G 12/256,800000,12,256,112,50,699
Nothing Phone 2 12/256,1150000,12,256,115,48,799
Google Pixel 8 8/128,1020000,8,128,135,45,849
Google Pixel 8a 8/128,1020000,8,128,135,45,859
Asus Zenfone 11 Ultra 12/256,1450000,12,256,125,50,900
Samsung Galaxy S23 FE 8/256,1020000,8,256,124,45,959
Google Pixel 8 Pro 12/256,1250000,12,256,145,50,999
Xiaomi 14 12/256,1800000,12,256,135,50,999
Oneplus 12 16/512,1500000,16,512,130,50,1089
Samsung Galaxy S24 8/256,1669140,8,256,133,55,1248
iQOO 12 5G 16/512,1450000,16,512,135,50,1299
i Tele 24 16/512,1450000,16,512,135,50,1359
Asus ROG Phone 8 12/256,2100000,12,256,130,50,1499
Nubia Z60 Ultra 16/512,2100000,16,512,135,60,1549
Honor Magic6 Pro 12/512,1750000,12,512,158,100,1599
iPhone 15 Plus 6/256,1300000,6,256,145,39.73333333,1644
iPhone 14 Pro 6/512,1425658,6,512,146,35.38333333,1658
iPhone 15 Pro 8/128,1520261,8,128,154,36.45,1664
Oneplus Open 8/128,1553155,8,128,130,40,1679
Oppo Find N3 8/128,1587000,8,128,132,44,1679
iPhone 14 Pro 6/1024,1425658,6,1024,146,35.38333333,1688
Samsung Galaxy S23 Ultra 12/512,1500255,12,512,140,67,1699
Xiaomi 14 Ultra 16/512,2100000,16,512,141,55,1699
Samsung Galaxy S24+ 8/512,1669140,8,512,133,60,1728
iPhone 14 Pro Max 6/512,1425658,6,512,146,43.48333333,1808
iPhone 15 Pro Max 8/256,1520261,8,256,154,43.45,1854
Samsung Galaxy S24 Ultra 12/256,1850000,12,256,144,68,1928
Vivo X100 Pro 16/512,1650000,16,512,150,55,1999
Oppo Find X7 Ultra 16/512,1750000,16,512,150,55,2009
Honor Magic V2 16/512,1650000,16,512,150,55,2059
Samsung Galaxy Z Fold 5 12/512,1750000,12,512,120,45,2188
Google Pixel Fold 12/256,1650000,12,256,140,48,2549
MockPhone A1 4/128,200000,4,128,40,40,150
MockPhone A2 6/256,210000,6,256,42,45,199
FauxModel Z1 8/512,250000,8,512,55,60,299
FauxModel Z2 6/256,240000,6,256,50,55,249
SampleDevice T1 4/512,220000,4,512,48,58,279
NovaTech 100 8/128,300000,8,128,60,30,280
NovaTech 200 8/256,350000,8,256,65,35,350
NovaTech 300 8/512,380000,8,512,70,40,450
Quantum Lite 12/256,400000,12,256,75,45,480
Quantum Pro 12/512,450000,12,512,80,50,550
Orion Spark 6/128,280000,6,128,58,42,260
Orion Blaze 8/256,320000,8,256,62,48,320
CyberCore X1 12/512,600000,12,512,90,55,620
CyberCore X2 16/512,700000,16,512,95,60,720
Pinnacle P1 8/256,550000,8,256,85,52,580
Pinnacle P2 12/512,650000,12,512,92,58,680
Evolve E1 8/128,500000,8,128,82,50,510
Evolve E2 8/256,580000,8,256,88,55,590
Vertex V1 12/256,750000,12,256,100,65,750
Vertex V2 16/512,850000,16,512,110,70,850
Apex A1 8/512,480000,8,512,82,60,499
Apex A2 12/256,620000,12,256,95,62,630
Zenith Z1 16/512,900000,16,512,115,75,950
Zenith Z2 12/256,800000,12,256,105,72,820
Legacy L1 8/256,780000,8,256,102,68,780
Legacy L2 12/512,920000,12,512,118,78,980
Stellar S1 8/128,950000,8,128,120,60,990
Stellar S2 12/256,1100000,12,256,125,65,1150
Cosmos C1 12/512,1200000,12,512,130,70,1250
Cosmos C2 16/256,1300000,16,256,135,75,1350
GalaxyMock M1 8/256,1400000,8,256,140,80,1450
GalaxyMock M2 12/512,1500000,12,512,145,85,1550
iPhoneMock SE 6/128,1000000,6,128,110,40,1050
iPhoneMock 1 8/256,1200000,8,256,120,45,1250
PixelMock P1 12/512,1350000,12,512,138,55,1380
PixelMock P2 8/256,1250000,8,256,132,52,1280
Rift R1 16/512,1600000,16,512,150,90,1650
Rift R2 12/256,1550000,12,256,148,88,1600
Surge S1 8/512,1450000,8,512,142,82,1500
Surge S2 12/256,1520000,12,256,146,86,1580
Momentum M1 16/256,1700000,16,256,152,92,1750
Momentum M2 12/512,1650000,12,512,150,90,1700
Odyssey O1 8/256,1800000,8,256,155,95,1850
Odyssey O2 12/512,1900000,12,512,158,98,1950
Helios H1 16/512,2000000,16,512,160,100,2100
Helios H2 12/256,1950000,12,256,159,99,2050
Titan T1 16/256,2200000,16,256,165,105,2300
Titan T2 12/512,2150000,12,512,162,102,2250
Genesis G1 16/512,2300000,16,512,170,110,2500
"""
phones_data_original = pd.read_csv(io.StringIO(phone_data_string))

class PhoneRecommenderApp(tk.Tk):
    def __init__(self):
        super().__init__()

        # --- Window Setup ---
        self.title("RAM: Rapid Access Mobile Recommender")
        self.geometry("1200x750")
        self.minsize(900, 600)
        self.configure(bg="#F0F2F5")

        # --- State Tracking ---
        self.expanded_cards = set()

        # --- Fonts and Colors ---
        self.font_main = ("Segoe UI", 10)
        self.font_bold = ("Segoe UI", 10, "bold")
        self.font_header = ("Segoe UI", 28, "bold")
        self.font_subheader = ("Segoe UI", 16, "bold")
        self.font_card_title = ("Segoe UI", 14, "bold")
        self.font_rank = ("Segoe UI", 22, "bold")
        self.font_points = ("Segoe UI", 12)
        self.font_highlight_title = ("Segoe UI", 10, "bold")
        self.font_highlight_body = ("Segoe UI", 9)
        
        self.COLOR_BG = "#F0F2F5"
        self.COLOR_SIDEBAR = "#FFFFFF"
        self.COLOR_CARD = "#FFFFFF"
        self.COLOR_TEXT = "#262626"
        self.COLOR_TEXT_SECONDARY = "#6E6E6E"
        self.COLOR_ACCENT = "#2563EB"
        self.COLOR_BORDER = "#E0E0E0"
        self.COLOR_HOVER = "#F5F8FE"
        self.COLOR_ACTIVE = "#F5F8FE" # The color for an expanded card
        self.stat_colors = ["#3B82F6", "#10B981", "#F59E0B", "#EF4444"]

        # --- Data Analysis for Highlights ---
        self.phones_data = phones_data_original.copy()
        self.stat_quantiles = {
            'Benchmark': self.phones_data['Benchmark'].quantile([0.25, 0.75]),
            'Camera': self.phones_data['Camera'].quantile([0.25, 0.75]),
            'Battery': self.phones_data['Battery'].quantile([0.25, 0.75]),
            'Price': self.phones_data['Price'].quantile([0.25, 0.75])
        }
        self.max_stats = {
            'Benchmark': self.phones_data['Benchmark'].max(),
            'Camera': self.phones_data['Camera'].max(),
            'Battery': self.phones_data['Battery'].max(),
            'Price': self.phones_data['Price'].max()
        }

        # --- Styling ---
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background=self.COLOR_BG)
        style.configure("TLabel", background=self.COLOR_BG, foreground=self.COLOR_TEXT, font=self.font_main)
        style.configure("Sidebar.TFrame", background=self.COLOR_SIDEBAR)
        style.configure("Toggle.TRadiobutton", background=self.COLOR_SIDEBAR, foreground=self.COLOR_TEXT, font=self.font_main, borderwidth=1, relief="solid", anchor="center", padding=10)
        style.map("Toggle.TRadiobutton", background=[('active', '#EBF0FA'), ('selected', self.COLOR_ACCENT)], foreground=[('selected', self.COLOR_SIDEBAR)])

        # --- Data Definitions & Variables ---
        self.price_ranges = {'All Prices': (0, 5000), 'Low (S$0-500)': (0, 500), 'Medium (S$501-1000)': (501, 1000), 'High (S$1001-1500)': (1001, 1500), 'Ultra (S$1501+)': (1501, 5000)}
        self.storage_options = {'All Storage': 0, '128 GB': 128, '256 GB': 256, '512 GB': 512}
        
        self.price_var = tk.StringVar(value='All Prices')
        self.storage_var = tk.StringVar(value='All Storage')

        # --- Layout Configuration ---
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- UI Creation ---
        self._create_sidebar()
        self._create_main_content()

        # --- Initial Load ---
        self.update_recommendations()

    def _create_sidebar(self):
        self.sidebar_frame = ttk.Frame(self, width=280, style="Sidebar.TFrame")
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.pack_propagate(False)
        
        logo_frame = ttk.Frame(self.sidebar_frame, style="Sidebar.TFrame")
        logo_frame.pack(padx=20, pady=(20, 30), fill="x")
        ttk.Label(logo_frame, text="RAM", font=self.font_header, background=self.COLOR_SIDEBAR, foreground=self.COLOR_ACCENT).pack(anchor="w")
        ttk.Label(logo_frame, text="Rapid Access Mobile", font=self.font_main, background=self.COLOR_SIDEBAR, foreground=self.COLOR_TEXT_SECONDARY).pack(anchor="w")

        self._create_filter_group("Price Range", self.price_ranges, self.price_var, self._create_price_icon)
        self._create_filter_group("Storage Capacity", self.storage_options, self.storage_var, self._create_storage_icon)

    def _create_main_content(self):
        self.main_frame = ttk.Frame(self)
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(1, weight=1)
        
        ttk.Label(self.main_frame, text="Top 5 Recommendations", font=self.font_subheader).grid(row=0, column=0, sticky="w", pady=(0,10))

        self.canvas = tk.Canvas(self.main_frame, bg=self.COLOR_BG, highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.main_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas, style="TFrame")

        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.canvas.grid(row=1, column=0, sticky="nsew")
        self.scrollbar.grid(row=1, column=1, sticky="ns")
        
        self.result_cards = []
        
    def _create_filter_group(self, title, options, variable, icon_drawer):
        frame = ttk.Frame(self.sidebar_frame, style="Sidebar.TFrame")
        frame.pack(padx=20, pady=10, fill="x")
        
        title_frame = ttk.Frame(frame, style="Sidebar.TFrame")
        title_frame.pack(fill="x", pady=(0, 10))
        icon_canvas = tk.Canvas(title_frame, width=20, height=20, bg=self.COLOR_SIDEBAR, highlightthickness=0)
        icon_canvas.pack(side="left", padx=(0, 5))
        icon_drawer(icon_canvas)
        ttk.Label(title_frame, text=title, font=self.font_bold, background=self.COLOR_SIDEBAR).pack(side="left")

        for text in options:
            rb = ttk.Radiobutton(frame, text=text, variable=variable, value=text, command=self.update_recommendations, style="Toggle.TRadiobutton")
            rb.pack(fill="x", pady=2)
            
    def _create_price_icon(self, canvas):
        canvas.create_text(10, 10, text="$", font=("Segoe UI", 12, "bold"), fill=self.COLOR_TEXT_SECONDARY)

    def _create_storage_icon(self, canvas):
        canvas.create_rectangle(4, 4, 16, 16, outline=self.COLOR_TEXT_SECONDARY, width=1.5)
        canvas.create_line(4, 8, 16, 8, fill=self.COLOR_TEXT_SECONDARY, width=1.5)
        canvas.create_line(8, 4, 8, 8, fill=self.COLOR_TEXT_SECONDARY, width=1.5)

    def calculate_points(self, df, column_name, ascending=False):
        points_col = f'{column_name}Points'
        df_sorted = df.copy().sort_values(by=[column_name], ascending=ascending)
        df_sorted.iloc[:min(len(df_sorted), 5), df_sorted.columns.get_loc(points_col)] = [5, 4, 3, 2, 1]
        return df_sorted.groupby('Name')[points_col].sum().reset_index()

    def _generate_personalized_highlights(self, phone):
        strengths = []
        weaknesses = []
        q = self.stat_quantiles

        if phone['Benchmark'] > q['Benchmark'][0.75]: strengths.append("top-tier performance for demanding apps and gaming")
        elif phone['Benchmark'] < q['Benchmark'][0.25]: weaknesses.append("performance best suited for everyday tasks like browsing and messaging")
        
        if phone['Camera'] > q['Camera'][0.75]: strengths.append("an exceptional camera system for stunning photos and videos")
        elif phone['Camera'] < q['Camera'][0.25]: weaknesses.append("a functional camera for reliable, everyday snapshots")
            
        if phone['Battery'] > q['Battery'][0.75]: strengths.append("outstanding battery life that will comfortably last all day")
        elif phone['Battery'] < q['Battery'][0.25]: weaknesses.append("a battery that may require a midday top-up with heavy use")

        if phone['Price'] < q['Price'][0.25]: strengths.append("excellent value, offering great features for its price")
        elif phone['Price'] > q['Price'][0.75]: weaknesses.append("being a premium investment with a higher price point")

        if not strengths and not weaknesses:
            return "This is a well-balanced, all-around device that offers reliable performance across the board without any major trade-offs."

        summary = ""
        if strengths:
            summary += "Strengths:\n • " + "\n • ".join(s.capitalize() for s in strengths) + ".\n"
        if weaknesses:
            summary += "\nWeaknesses:\n • " + "\n • ".join(w.capitalize() for w in weaknesses) + "."
            
        return summary.strip()

    def update_recommendations(self, *args):
        # (Core recommendation logic remains the same)
        price_range = self.price_ranges[self.price_var.get()]
        storage_capacity = self.storage_options[self.storage_var.get()]

        filtered_storage = self.phones_data[self.phones_data['Storage'] == storage_capacity] if storage_capacity != 0 else self.phones_data
        filtered_price = filtered_storage[(filtered_storage['Price'] >= price_range[0]) & (filtered_storage['Price'] <= price_range[1])]

        if filtered_price.empty: return self.display_results([])

        dfs = [self.calculate_points(filtered_price.assign(**{f'{col}Points': 0}), col, asc) for col, asc in [('Benchmark', False), ('Camera', False), ('Battery', False), ('Price', True)]]
        from functools import reduce
        combined = reduce(lambda left, right: pd.merge(left, right, on='Name', how='outer'), dfs).fillna(0)
        
        point_cols = [col for col in combined.columns if 'Points' in col]
        combined['TotalPoints'] = combined[point_cols].sum(axis=1)
        
        final_results = pd.merge(combined, self.phones_data, on='Name', how='left').sort_values(by='TotalPoints', ascending=False)
        self.display_results(final_results.head(5).to_dict(orient='records'))

    def display_results(self, results):
        for card in self.result_cards: card.destroy()
        self.result_cards.clear()
        self.expanded_cards.clear()
        self.scrollable_frame.grid_columnconfigure(0, weight=1)

        if not results:
            no_results_frame = tk.Frame(self.scrollable_frame, bg=self.COLOR_CARD, highlightbackground=self.COLOR_BORDER, highlightthickness=1)
            no_results_frame.grid(padx=10, pady=10, sticky="ew")
            tk.Label(no_results_frame, text="No phones found for this selection.\nTry different filters.", font=self.font_main, justify="center", bg=self.COLOR_CARD, fg=self.COLOR_TEXT).pack(pady=50)
            self.result_cards.append(no_results_frame)
            return

        for i, phone in enumerate(results): self.create_result_card(i, phone)

    def create_result_card(self, i, phone):
        card = tk.Frame(self.scrollable_frame, bg=self.COLOR_CARD, highlightbackground=self.COLOR_BORDER, highlightthickness=1)
        card.grid(row=i, column=0, padx=0, pady=8, sticky="ew")
        self.result_cards.append(card)

        # --- Card Layout ---
        card.grid_columnconfigure(1, weight=1)
        
        rank_label = tk.Label(card, text=f"#{i+1}", font=self.font_rank, bg=self.COLOR_CARD, fg=self.COLOR_ACCENT)
        rank_label.grid(row=0, column=0, sticky="ns", padx=20, pady=20)

        name_label = tk.Label(card, text=phone['Name'], font=self.font_card_title, bg=self.COLOR_CARD, fg=self.COLOR_TEXT)
        name_label.grid(row=0, column=1, sticky="w", padx=10, pady=(15, 0))

        points_label = tk.Label(card, text=f"{phone['TotalPoints']:.0f} Total Points", font=self.font_points, bg=self.COLOR_CARD, fg=self.COLOR_TEXT_SECONDARY)
        points_label.grid(row=1, column=1, sticky="w", padx=10, pady=(0, 15))

        stats_frame = tk.Frame(card, bg=self.COLOR_CARD)
        stats_frame.grid(row=0, column=2, rowspan=2, padx=20, pady=15)
        
        self._create_stat_bar(stats_frame, 0, "Benchmark", phone['Benchmark'], self.max_stats['Benchmark'], f"{phone['Benchmark']:,}", self.stat_colors[0])
        self._create_stat_bar(stats_frame, 1, "Camera", phone['Camera'], self.max_stats['Camera'], f"{phone['Camera']:.0f}", self.stat_colors[1])
        self._create_stat_bar(stats_frame, 2, "Battery", phone['Battery'], self.max_stats['Battery'], f"{phone['Battery']:.0f}", self.stat_colors[2])
        self._create_stat_bar(stats_frame, 3, "Price", phone['Price'], self.max_stats['Price'], f"S${phone['Price']:,}", self.stat_colors[3], invert=True)

        self._bind_interaction(card, i, phone)

    def _bind_interaction(self, widget, index, phone_data):
        widget.bind("<Enter>", lambda e: self._on_hover(widget, index, enter=True))
        widget.bind("<Leave>", lambda e: self._on_hover(widget, index, enter=False))
        widget.bind("<Button-1>", lambda e: self.toggle_details(widget, index, phone_data))
        
        for child in widget.winfo_children():
            if isinstance(child, (tk.Frame, tk.Canvas, tk.Label)):
                child.bind("<Enter>", lambda e: self._on_hover(widget, index, enter=True))
                child.bind("<Leave>", lambda e: self._on_hover(widget, index, enter=False))
                child.bind("<Button-1>", lambda e: self.toggle_details(widget, index, phone_data))

    def _on_hover(self, widget, index, enter):
        if index not in self.expanded_cards:
            color = self.COLOR_HOVER if enter else self.COLOR_CARD
            border_color = self.COLOR_ACCENT if enter else self.COLOR_BORDER
            widget.configure(bg=color, highlightbackground=border_color)
            for child in widget.winfo_children():
                child.configure(bg=color)

    def toggle_details(self, card, index, phone_data):
        details_frame_name = f"details_{index}"
        
        if index in self.expanded_cards:
            self.expanded_cards.remove(index)
            card.nametowidget(details_frame_name).destroy()
            self._on_hover(card, index, enter=False) # Reset to normal state
        else:
            self.expanded_cards.add(index)
            card.configure(bg=self.COLOR_ACTIVE, highlightbackground=self.COLOR_ACCENT)
            
            details_frame = tk.Frame(card, name=details_frame_name, bg=self.COLOR_ACTIVE)
            details_frame.grid(row=2, column=0, columnspan=3, sticky="ew", padx=20, pady=(0, 15))
            
            highlight_text = self._generate_personalized_highlights(phone_data)
            
            tk.Label(details_frame, text=highlight_text, font=self.font_highlight_body, bg=self.COLOR_ACTIVE, fg=self.COLOR_TEXT, wraplength=card.winfo_width()-60, justify="left").pack(anchor="w")
            self._bind_interaction(details_frame, index, phone_data)

    def _create_stat_bar(self, parent, row, title, value, max_value, value_text, color, invert=False):
        BAR_WIDTH, BAR_HEIGHT = 120, 8
        frame = tk.Frame(parent, bg=self.COLOR_CARD)
        frame.grid(row=row, column=0, sticky="w", pady=2)

        tk.Label(frame, text=title, font=self.font_bold, bg=self.COLOR_CARD, fg=self.COLOR_TEXT_SECONDARY, width=10, anchor="w").pack(side="left")
        
        canvas = tk.Canvas(frame, width=BAR_WIDTH, height=BAR_HEIGHT, bg="#EAEAEA", highlightthickness=0)
        canvas.pack(side="left", padx=10)
        
        fill_ratio = (value / max_value) if max_value > 0 else 0
        if invert: fill_ratio = 1 - fill_ratio
        
        self._animate_bar(canvas, BAR_WIDTH * fill_ratio, color)

        tk.Label(frame, text=value_text, font=self.font_main, bg=self.COLOR_CARD, fg=self.COLOR_TEXT, width=10, anchor="w").pack(side="left")

    def _animate_bar(self, canvas, final_width, color, steps=20):
        # (Animation logic unchanged)
        width_step = final_width / steps
        def update_step(step):
            current_width = step * width_step
            canvas.delete("progress")
            canvas.create_rectangle(0, 0, current_width, 10, fill=color, tags="progress", outline="")
            if step < steps: self.after(10, lambda: update_step(step + 1))
        update_step(1)

if __name__ == "__main__":
    app = PhoneRecommenderApp()
    app.mainloop()

