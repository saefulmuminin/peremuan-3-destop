import tkinter as tk
from tkinter import messagebox
from controllers.controller_auth import AuthController
from theme import Theme

class LoginView:
    """Modern Login View"""
    
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.root.title("Sistem Absensi")
        self.root.geometry("500x600")
        self.root.configure(bg=Theme.BACKGROUND)
        self.root.resizable(False, False)
        
        # Center window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (500 // 2)
        y = (self.root.winfo_screenheight() // 2) - (600 // 2)
        self.root.geometry(f"+{x}+{y}")
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create modern login widgets"""
        # Main container
        main_container = tk.Frame(self.root, bg=Theme.BACKGROUND)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Top spacer
        spacer_top = tk.Frame(main_container, bg=Theme.BACKGROUND, height=40)
        spacer_top.pack(fill=tk.X)
        
        # Card container
        card = tk.Frame(main_container, bg=Theme.SURFACE)
        card.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        # Header with gradient effect
        header = tk.Frame(card, bg=Theme.PRIMARY)
        header.pack(fill=tk.X, pady=0, padx=0)
        
        # Logo/Title
        title_label = tk.Label(
            header,
            text="Sistem Absensi",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_3XL, "bold"),
            bg=Theme.PRIMARY,
            fg=Theme.SURFACE,
            pady=20
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            header,
            text="Manajemen Kehadiran",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_BASE),
            bg=Theme.PRIMARY,
            fg=Theme.TEXT_TERTIARY,
            pady=10
        )
        subtitle_label.pack()
        
        # Form container
        form_container = tk.Frame(card, bg=Theme.SURFACE)
        form_container.pack(fill=tk.BOTH, expand=True, pady=20, padx=20)
        
        # Username field
        username_label = tk.Label(
            form_container,
            text="Username",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.SURFACE,
            fg=Theme.TEXT
        )
        username_label.pack(anchor=tk.W, pady=5)
        
        self.username_entry = tk.Entry(
            form_container,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_BASE),
            width=30,
            relief=tk.FLAT,
            bg=Theme.BACKGROUND,
            fg=Theme.TEXT,
            insertbackground=Theme.PRIMARY
        )
        self.username_entry.pack(fill=tk.X, pady=10, ipady=10)
        self.username_entry.focus()
        self._add_entry_border(self.username_entry, form_container)
        
        # Password field
        password_label = tk.Label(
            form_container,
            text="Password",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.SURFACE,
            fg=Theme.TEXT
        )
        password_label.pack(anchor=tk.W, pady=5)
        
        self.password_entry = tk.Entry(
            form_container,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_BASE),
            width=30,
            relief=tk.FLAT,
            bg=Theme.BACKGROUND,
            fg=Theme.TEXT,
            show="•",
            insertbackground=Theme.PRIMARY
        )
        self.password_entry.pack(fill=tk.X, pady=15, ipady=10)
        self.password_entry.bind('<Return>', lambda e: self.login())
        self._add_entry_border(self.password_entry, form_container)
        
        # Login button
        login_btn = tk.Button(
            form_container,
            text="LOGIN",
            command=self.login,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_LARGE, "bold"),
            bg=Theme.PRIMARY,
            fg=Theme.SURFACE,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=Theme.PRIMARY_HOVER,
            activeforeground=Theme.SURFACE,
            bd=0,
            pady=12
        )
        login_btn.pack(fill=tk.X, pady=6)
        
        # Clear button
        clear_btn = tk.Button(
            form_container,
            text="CLEAR",
            command=self.clear_fields,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_LARGE, "bold"),
            bg=Theme.BORDER,
            fg=Theme.TEXT,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=Theme.TEXT_TERTIARY,
            activeforeground=Theme.SURFACE,
            bd=0,
            pady=12
        )
        clear_btn.pack(fill=tk.X)
        
        # Demo info
        demo_frame = tk.Frame(main_container, bg=Theme.BACKGROUND)
        demo_frame.pack(fill=tk.X, pady=20)
        
        demo_label = tk.Label(
            demo_frame,
            text="Demo Account",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL, "bold"),
            bg=Theme.BACKGROUND,
            fg=Theme.TEXT_SECONDARY
        )
        demo_label.pack()
        
        demo_text = tk.Label(
            demo_frame,
            text="Dosen: dosen1/123456  •  Mahasiswa: mahasiswa1/123456",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL),
            bg=Theme.BACKGROUND,
            fg=Theme.TEXT_TERTIARY
        )
        demo_text.pack()
    
    def _add_entry_border(self, entry, parent):
        """Add visual border to entry"""
        # This is a simplified approach - in production use custom widgets
        entry.config(highlightthickness=1, highlightbackground=Theme.BORDER, highlightcolor=Theme.PRIMARY)
    
    def login(self):
        """Perform login"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showwarning("Validasi", "Username dan password tidak boleh kosong!")
            return
        
        result = AuthController.login(username, password)
        
        if result['success']:
            messagebox.showinfo("Berhasil", "Login berhasil! Selamat datang.")
            self.on_login_success(result['user'])
        else:
            messagebox.showerror("Gagal", "Username atau password salah.")
    
    def clear_fields(self):
        """Clear input fields"""
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.username_entry.focus()
