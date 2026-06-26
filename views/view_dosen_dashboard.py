import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime, date
from controllers.controller_absensi import AbsensiController
from controllers.controller_report import ReportController
from theme import Theme

class DosenDashboard:
    """Modern Dashboard untuk Dosen"""
    
    def __init__(self, root, user, on_logout):
        self.root = root
        self.user = user
        self.on_logout = on_logout
        self.root.title(f"Dashboard Dosen - {user['nama']}")
        self.root.geometry("1100x750")
        self.root.configure(bg=Theme.BACKGROUND)
        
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
            rowheight=28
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
            text=f"Dashboard Dosen - {self.user['nama']}",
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
            text=f"NIB: {self.user['nib'] or self.user['username']} (ID: {self.user['id']}) • Kelola Absensi Mahasiswa",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_SMALL),
            bg=Theme.PRIMARY,
            fg=Theme.TEXT_TERTIARY
        )
        subtitle_label.pack(anchor=tk.W)
        
        # Main content
        content = tk.Frame(self.root, bg=Theme.BACKGROUND)
        content.pack(fill=tk.BOTH, expand=True, padx=Theme.PADDING_XL, pady=Theme.PADDING_XL)
        
        # Tabs
        notebook = ttk.Notebook(content)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Configure notebook style
        style = ttk.Style()
        style.configure('TNotebook', background=Theme.BACKGROUND)
        style.configure('TNotebook.Tab', font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM))
        
        # Tab 1: Absensi Hari Ini
        tab1 = ttk.Frame(notebook)
        notebook.add(tab1, text="📋 Absensi Hari Ini")
        self.create_absensi_today_tab(tab1)
        
        # Tab 2: Laporan Bulanan
        tab2 = ttk.Frame(notebook)
        notebook.add(tab2, text="📊 Laporan Bulanan")
        self.create_laporan_tab(tab2)
    
    def create_absensi_today_tab(self, parent):
        """Create absensi hari ini tab"""
        # Toolbar
        toolbar = tk.Frame(parent, bg=Theme.SURFACE)
        toolbar.pack(fill=tk.X, padx=Theme.PADDING_LG, pady=Theme.PADDING_LG)
        
        tk.Label(
            toolbar,
            text="Pilih Tanggal:",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.SURFACE,
            fg=Theme.TEXT
        ).pack(side=tk.LEFT, padx=Theme.PADDING_MD)
        
        self.date_entry = tk.Entry(
            toolbar,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_BASE),
            width=15,
            relief=tk.FLAT,
            bg=Theme.BACKGROUND,
            fg=Theme.TEXT
        )
        self.date_entry.insert(0, str(date.today()))
        self.date_entry.pack(side=tk.LEFT, padx=Theme.PADDING_MD, ipady=6)
        
        refresh_btn = tk.Button(
            toolbar,
            text="🔄 REFRESH",
            command=self.refresh_absensi_today,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.INFO,
            fg=Theme.SURFACE,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground="#0369a1",
            bd=0,
            padx=Theme.PADDING_LG,
            pady=Theme.PADDING_SM
        )
        refresh_btn.pack(side=tk.LEFT)
        
        # Treeview
        tree_frame = tk.Frame(parent, bg=Theme.SURFACE)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=Theme.PADDING_LG, pady=Theme.PADDING_LG)
        
        columns = ('No', 'Nama', 'NIM', 'Status', 'Jam Masuk', 'Jam Pulang', 'Keterangan')
        self.tree_today = ttk.Treeview(
            tree_frame,
            columns=columns,
            height=20,
            show='headings'
        )
        
        # Define headings
        self.tree_today.heading('No', text='No')
        self.tree_today.heading('Nama', text='Nama')
        self.tree_today.heading('NIM', text='NIM')
        self.tree_today.heading('Status', text='Status')
        self.tree_today.heading('Jam Masuk', text='Jam Masuk')
        self.tree_today.heading('Jam Pulang', text='Jam Pulang')
        self.tree_today.heading('Keterangan', text='Keterangan')
        
        # Define column widths
        self.tree_today.column('No', width=40)
        self.tree_today.column('Nama', width=130)
        self.tree_today.column('NIM', width=110)
        self.tree_today.column('Status', width=100)
        self.tree_today.column('Jam Masuk', width=120)
        self.tree_today.column('Jam Pulang', width=120)
        self.tree_today.column('Keterangan', width=130)
        
        self.tree_today.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree_today.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_today.configure(yscrollcommand=scrollbar.set)
        
        # Configure tags
        self.tree_today.tag_configure('hadir', background=Theme.SUCCESS_LIGHT, foreground=Theme.SURFACE)
        self.tree_today.tag_configure('belum', background=Theme.BORDER, foreground=Theme.TEXT)
        self.tree_today.tag_configure('izin', background=Theme.INFO, foreground=Theme.SURFACE)
        self.tree_today.tag_configure('sakit', background=Theme.WARNING, foreground=Theme.SURFACE)
        self.tree_today.tag_configure('alpha', background=Theme.DANGER, foreground=Theme.SURFACE)
        
        self.refresh_absensi_today()
    
    def create_laporan_tab(self, parent):
        """Create laporan bulanan tab"""
        # Filter toolbar
        toolbar = tk.Frame(parent, bg=Theme.SURFACE)
        toolbar.pack(fill=tk.X, padx=Theme.PADDING_LG, pady=Theme.PADDING_LG)
        
        tk.Label(
            toolbar,
            text="Bulan:",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.SURFACE,
            fg=Theme.TEXT
        ).pack(side=tk.LEFT, padx=Theme.PADDING_SM)
        
        self.bulan_var = tk.StringVar(value=str(date.today().month))
        bulan_spin = ttk.Spinbox(
            toolbar,
            from_=1,
            to=12,
            textvariable=self.bulan_var,
            width=5,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_BASE)
        )
        bulan_spin.pack(side=tk.LEFT, padx=Theme.PADDING_LG)
        
        tk.Label(
            toolbar,
            text="Tahun:",
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.SURFACE,
            fg=Theme.TEXT
        ).pack(side=tk.LEFT, padx=Theme.PADDING_SM)
        
        self.tahun_var = tk.StringVar(value=str(date.today().year))
        tahun_spin = ttk.Spinbox(
            toolbar,
            from_=2020,
            to=2030,
            textvariable=self.tahun_var,
            width=5,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_BASE)
        )
        tahun_spin.pack(side=tk.LEFT, padx=Theme.PADDING_MD)
        
        cari_btn = tk.Button(
            toolbar,
            text="🔍 CARI",
            command=self.load_laporan,
            font=(Theme.FONT_FAMILY, Theme.FONT_SIZE_MEDIUM, "bold"),
            bg=Theme.SUCCESS,
            fg=Theme.SURFACE,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground="#15803d",
            bd=0,
            padx=Theme.PADDING_LG,
            pady=Theme.PADDING_SM
        )
        cari_btn.pack(side=tk.LEFT)
        
        # Treeview
        tree_frame = tk.Frame(parent, bg=Theme.SURFACE)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=Theme.PADDING_LG, pady=Theme.PADDING_LG)
        
        columns = ('No', 'Nama', 'NIM', 'Hadir', 'Izin', 'Sakit', 'Alpha')
        self.tree_report = ttk.Treeview(
            tree_frame,
            columns=columns,
            height=20,
            show='headings'
        )
        
        # Define headings
        self.tree_report.heading('No', text='No')
        self.tree_report.heading('Nama', text='Nama')
        self.tree_report.heading('NIM', text='NIM')
        self.tree_report.heading('Hadir', text='✓ Hadir')
        self.tree_report.heading('Izin', text='ℹ Izin')
        self.tree_report.heading('Sakit', text='! Sakit')
        self.tree_report.heading('Alpha', text='✗ Alpha')
        
        # Define column widths
        self.tree_report.column('No', width=40)
        self.tree_report.column('Nama', width=150)
        self.tree_report.column('NIM', width=120)
        self.tree_report.column('Hadir', width=80)
        self.tree_report.column('Izin', width=80)
        self.tree_report.column('Sakit', width=80)
        self.tree_report.column('Alpha', width=80)
        
        self.tree_report.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree_report.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_report.configure(yscrollcommand=scrollbar.set)
        
        # Configure tags for report
        self.tree_report.tag_configure('header', background=Theme.PRIMARY)
        
        self.load_laporan()
    
    def refresh_absensi_today(self):
        """Refresh absensi hari ini"""
        tanggal = self.date_entry.get().strip()
        
        for item in self.tree_today.get_children():
            self.tree_today.delete(item)
        
        result = AbsensiController.get_all_absensi_hari_ini(tanggal)
        
        no = 1
        for item in result['data']:
            status_tag = item['status'].lower()
            if status_tag == 'belum absen':
                status_tag = 'belum'
            
            self.tree_today.insert(
                '',
                'end',
                values=(
                    no,
                    item['nama'],
                    item['nim'] or item['username'],
                    item['status'].upper(),
                    item['jam_masuk'],
                    item['jam_pulang'],
                    item['keterangan']
                ),
                tags=(status_tag,)
            )
            no += 1
    
    def load_laporan(self):
        """Load laporan bulanan"""
        bulan = int(self.bulan_var.get())
        tahun = int(self.tahun_var.get())
        
        for item in self.tree_report.get_children():
            self.tree_report.delete(item)
        
        result = ReportController.get_laporan_bulanan(bulan, tahun)
        
        no = 1
        for item in result['data']:
            hadir = item['hadir'] or 0
            izin = item['izin'] or 0
            sakit = item['sakit'] or 0
            alpha = item['alpha'] or 0
            
            self.tree_report.insert(
                '',
                'end',
                values=(
                    no,
                    item['nama'],
                    item['nim'] or item['username'],
                    hadir,
                    izin,
                    sakit,
                    alpha
                )
            )
            no += 1
    
    def logout(self):
        """Logout"""
        if messagebox.askyesno("Logout", "Anda yakin ingin logout?"):
            self.on_logout()
