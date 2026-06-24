import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime, date
from controllers.controller_absensi import AbsensiController
from theme import Theme

class MahasiswaDashboard:
    """Modern Dashboard untuk Mahasiswa"""
    
    def __init__(self, root, user, on_logout):
        self.root = root
        self.user = user
        self.on_logout = on_logout
        self.root.title(f"Dashboard Mahasiswa - {user['nama']}")
        self.root.geometry("900x700")
        self.root.configure(bg=Theme.BACKGROUND)
        
        # Configure treeview style
        self.setup_treeview_style()
        self.create_widgets()
    
    def setup_treeview_style(self):
        """Setup custom treeview style"""
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Treeview',
            background=Theme.SURFACE,
            foreground=Theme.TEXT,
            fieldbackground=Theme.SURFACE,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_BASE),
            rowheight=30
        )
        style.configure('Treeview.Heading',
            background=Theme.PRIMARY_LIGHT,
            foreground=Theme.SURFACE,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold")
        )
        style.map('Treeview', background=[('selected', Theme.SECONDARY_LIGHT)])
        style.map('Treeview.Heading', background=[('active', Theme.PRIMARY)])
    
    def create_widgets(self):
        """Create modern dashboard widgets"""
        # Header
        header = tk.Frame(self.root, bg=Theme.PRIMARY)
        header.pack(fill=tk.X)
        
        header_content = tk.Frame(header, bg=Theme.PRIMARY)
        header_content.pack(fill=tk.X, padx=Theme.PADDING_XL, pady=Theme.PADDING_XL)
        
        # Header title
        title_frame = tk.Frame(header_content, bg=Theme.PRIMARY)
        title_frame.pack(fill=tk.X, pady=10)
        
        title_label = tk.Label(
            title_frame,
            text=f"Selamat Datang, {self.user['nama']}",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_3XL, "bold"),
            bg=Theme.PRIMARY,
            fg=Theme.SURFACE
        )
        title_label.pack(side=tk.LEFT)
        
        logout_btn = tk.Button(
            title_frame,
            text="LOGOUT",
            command=self.logout,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.DANGER,
            fg=Theme.SURFACE,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground="#b91c1c",
            bd=0,
            padx=Theme.PADDING_LG,
            pady=Theme.PADDING_SM
        )
        logout_btn.pack(side=tk.RIGHT)
        
        # Subtitle
        subtitle_label = tk.Label(
            header_content,
            text=f"ID: {self.user['id']} • Role: Mahasiswa",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL),
            bg=Theme.PRIMARY,
            fg=Theme.TEXT_TERTIARY
        )
        subtitle_label.pack(anchor=tk.W)
        
        # Main content
        content = tk.Frame(self.root, bg=Theme.BACKGROUND)
        content.pack(fill=tk.BOTH, expand=True, padx=Theme.PADDING_XL, pady=Theme.PADDING_XL)
        
        # Status card
        status_card = tk.Frame(content, bg=Theme.SURFACE)
        status_card.pack(fill=tk.X, pady=Theme.PADDING_XL)
        
        status_title = tk.Label(
            status_card,
            text="Status Absensi Hari Ini",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_LARGE, "bold"),
            bg=Theme.SURFACE,
            fg=Theme.TEXT,
            pady=Theme.PADDING_MD
        )
        status_title.pack(anchor=tk.W, padx=Theme.PADDING_LG)
        
        self.status_label = tk.Label(
            status_card,
            text="",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM),
            bg=Theme.SURFACE,
            fg=Theme.SECONDARY_LIGHT,
            pady=Theme.PADDING_LG
        )
        self.status_label.pack(anchor=tk.W, padx=Theme.PADDING_LG)
        
        # Actions container
        actions_container = tk.Frame(content, bg=Theme.SURFACE)
        actions_container.pack(fill=tk.X, pady=Theme.PADDING_XL)
        
        actions_title = tk.Label(
            actions_container,
            text="Aksi Absensi",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_LARGE, "bold"),
            bg=Theme.SURFACE,
            fg=Theme.TEXT,
            pady=Theme.PADDING_MD
        )
        actions_title.pack(anchor=tk.W, padx=Theme.PADDING_LG)
        
        buttons_frame = tk.Frame(actions_container, bg=Theme.SURFACE)
        buttons_frame.pack(fill=tk.X, padx=Theme.PADDING_LG, pady=Theme.PADDING_LG)
        
        # Absen masuk button
        absen_masuk_btn = tk.Button(
            buttons_frame,
            text="✓ ABSEN MASUK",
            command=self.absen_masuk,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.SUCCESS_LIGHT,
            fg=Theme.SURFACE,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=Theme.SUCCESS,
            bd=0,
            padx=Theme.PADDING_XL,
            pady=Theme.PADDING_MD
        )
        absen_masuk_btn.pack(side=tk.LEFT, padx=Theme.PADDING_MD)
        
        # Absen pulang button
        absen_pulang_btn = tk.Button(
            buttons_frame,
            text="✗ ABSEN PULANG",
            command=self.absen_pulang,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.WARNING,
            fg=Theme.SURFACE,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground="#c2410c",
            bd=0,
            padx=Theme.PADDING_XL,
            pady=Theme.PADDING_MD
        )
        absen_pulang_btn.pack(side=tk.LEFT)
        
        # History section
        history_title = tk.Label(
            content,
            text="Riwayat Absensi",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_LARGE, "bold"),
            bg=Theme.BACKGROUND,
            fg=Theme.TEXT
        )
        history_title.pack(anchor=tk.W, pady=Theme.PADDING_LG)
        
        # Treeview with scrollbar
        tree_frame = tk.Frame(content, bg=Theme.SURFACE)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        columns = ('Tanggal', 'Jam Masuk', 'Jam Pulang', 'Status', 'Keterangan')
        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            height=15,
            show='headings'
        )
        
        # Define headings
        self.tree.heading('Tanggal', text='Tanggal')
        self.tree.heading('Jam Masuk', text='Jam Masuk')
        self.tree.heading('Jam Pulang', text='Jam Pulang')
        self.tree.heading('Status', text='Status')
        self.tree.heading('Keterangan', text='Keterangan')
        
        # Define column widths
        self.tree.column('Tanggal', width=120)
        self.tree.column('Jam Masuk', width=120)
        self.tree.column('Jam Pulang', width=120)
        self.tree.column('Status', width=100)
        self.tree.column('Keterangan', width=150)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.load_history()
        self.update_status()
    
    def absen_masuk(self):
        """Absen masuk"""
        result = AbsensiController.absen_masuk(self.user['id'])
        if result['success']:
            messagebox.showinfo("✓ Sukses", result['message'])
            self.update_status()
            self.load_history()
        else:
            messagebox.showwarning("ⓘ Info", result['message'])
    
    def absen_pulang(self):
        """Absen pulang"""
        result = AbsensiController.absen_pulang(self.user['id'])
        if result['success']:
            messagebox.showinfo("✓ Sukses", result['message'])
            self.update_status()
            self.load_history()
        else:
            messagebox.showwarning("ⓘ Info", result['message'])
    
    def load_history(self):
        """Load absensi history"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        result = AbsensiController.get_absensi_mahasiswa(self.user['id'])
        for absensi in result['data']:
            status_color = self._get_status_color(absensi['status'])
            self.tree.insert(
                '',
                'end',
                values=(
                    absensi['tanggal'],
                    absensi['jam_masuk'] or '-',
                    absensi['jam_pulang'] or '-',
                    absensi['status'].upper(),
                    absensi['keterangan'] or '-'
                ),
                tags=(status_color,)
            )
        
        # Configure tags for colors
        self.tree.tag_configure('hadir', background=Theme.SUCCESS_LIGHT, foreground=Theme.SURFACE)
        self.tree.tag_configure('pulang', background=Theme.SECONDARY_LIGHT, foreground=Theme.SURFACE)
        self.tree.tag_configure('izin', background=Theme.INFO, foreground=Theme.SURFACE)
        self.tree.tag_configure('sakit', background=Theme.WARNING, foreground=Theme.SURFACE)
        self.tree.tag_configure('alpha', background=Theme.DANGER, foreground=Theme.SURFACE)
    
    def _get_status_color(self, status):
        """Get color tag for status"""
        status_map = {
            'hadir': 'hadir',
            'izin': 'izin',
            'sakit': 'sakit',
            'alpha': 'alpha'
        }
        return status_map.get(status.lower(), 'pulang')
    
    def update_status(self):
        """Update status absensi hari ini"""
        today = str(date.today())
        from models.model_absensi import Absensi
        absensi = Absensi.get_by_user_and_date(self.user['id'], today)
        
        if absensi:
            jam_masuk = absensi['jam_masuk'] or '-'
            jam_pulang = absensi['jam_pulang'] or '-'
            status_icon = {'hadir': '✓', 'izin': 'ℹ', 'sakit': '!', 'alpha': '✗'}.get(absensi['status'], '')
            status_text = f"{status_icon} {absensi['status'].upper()} | Masuk: {jam_masuk} | Pulang: {jam_pulang}"
        else:
            status_text = "Belum melakukan absensi hari ini"
        
        self.status_label.config(text=status_text)
    
    def logout(self):
        """Logout"""
        if messagebox.askyesno("Logout", "Anda yakin ingin logout?"):
            self.on_logout()
