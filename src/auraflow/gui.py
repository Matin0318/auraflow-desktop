import customtkinter as ctk
from tkinter import filedialog, messagebox
from auraflow.core import AuraEngine

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class AuraFlowApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("AuraFlow AI - Workspace Intelligence")
        self.geometry("900x650")
        self.resizable(False, False)

        self.sidebar = ctk.CTkFrame(self, width=180, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(self.sidebar, text="AuraFlow 🧠", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo.pack(pady=40, padx=20)

        self.btn_folder = ctk.CTkButton(self.sidebar, text="📁 Select Folder", command=self.select_folder)
        self.btn_folder.pack(pady=10, padx=20)

        self.main = ctk.CTkFrame(self, corner_radius=10)
        self.main.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.header = ctk.CTkLabel(self.main, text="Local Workspace Knowledge & Intelligence", font=ctk.CTkFont(size=18, weight="bold"))
        self.header.pack(pady=(20, 10))

        self.path_lbl = ctk.CTkLabel(self.main, text="No workspace selected", text_color="gray60")
        self.path_lbl.pack(pady=(0, 20))

        self.btn_run = ctk.CTkButton(self.main, text="🚀 Run AI Analysis", command=self.run_analysis, fg_color="#2ecc71", height=40)
        self.btn_run.pack(pady=10)

        self.results = ctk.CTkScrollableFrame(self.main, width=650, height=380)
        self.results.pack(pady=20, padx=10, fill="both", expand=True)

        self.selected_dir = None

    def select_folder(self):
        d = filedialog.askdirectory()
        if d:
            self.selected_dir = d
            self.path_lbl.configure(text=d, text_color="#2ecc71")

    def run_analysis(self):
        if not self.selected_dir:
            messagebox.showerror("Error", "Please select a folder first!")
            return
        for w in self.results.winfo_children():
            w.destroy()
        try:
            engine = AuraEngine(self.selected_dir)
            data = engine.analyze_workspace()

            ctk.CTkLabel(self.results, text=f"📊 Workspace Summary", font=ctk.CTkFont(size=16, weight="bold"), text_color="#3498db").pack(anchor="w", pady=5)
            ctk.CTkLabel(self.results, text=f"Total Files: {data['files_count']}").pack(anchor="w", padx=10)
            ctk.CTkLabel(self.results, text=f"Total Size: {data['total_size_kb']} KB").pack(anchor="w", padx=10)
            
            ctk.CTkLabel(self.results, text=f"\n📂 File Extensions Breakdown:", font=ctk.CTkFont(size=14, weight="bold"), text_color="#2ecc71").pack(anchor="w", pady=5)
            for ext, count in data["extensions"].items():
                ctk.CTkLabel(self.results, text=f"• {ext or 'No extension'}: {count} file(s)").pack(anchor="w", padx=20)
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    app = AuraFlowApp()
    app.mainloop()
