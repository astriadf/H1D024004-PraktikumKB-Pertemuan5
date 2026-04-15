# Nama  : Astria Dina Fitri
# NIM   : H1D024004
# Shift KRS : G
# Shift War : D

# ==============================================================
# SISTEM PAKAR DIAGNOSA PENYAKIT THT 
# ==============================================================

import tkinter as tk                                                                        # Library GUI bawaan Python
from tkinter import ttk, messagebox                                                         # Fitur tambahan 


# ==============================================================
# KNOWLEDGE BASE
# Berisi data penyakit beserta kode gejala terkait
# ==============================================================
KNOWLEDGE_BASE = {
    "P01": {
        "nama"   : "Tonsilitis",                                                            # Peradangan amandel
        "gejala" : {"G37", "G12", "G05", "G27", "G06", "G21"},                              # Set kode gejala penyakit ini
        "solusi" : (
            "1. Istirahat cukup dan perbanyak minum air hangat.\n"
            "2. Kumur dengan air garam hangat untuk meredakan nyeri.\n"
            "3. Konsumsi obat pereda nyeri seperti ibuprofen/parasetamol.\n"
            "4. Jika disebabkan bakteri, dokter akan meresepkan antibiotik.\n"
            "5. Tonsilektomi dipertimbangkan jika tonsil sering meradang."
        ),
    },
    "P02": {
        "nama"   : "Sinusitis Maksilaris",                                                  # Infeksi sinus pipi
        "gejala" : {"G37", "G12", "G27", "G17", "G33", "G36", "G29"},
        "solusi" : (
            "1. Gunakan dekongestan nasal untuk mengurangi pembengkakan.\n"
            "2. Lakukan irigasi hidung (cuci hidung) dengan larutan salin.\n"
            "3. Kompres hangat pada area pipi untuk meredakan nyeri.\n"
            "4. Antibiotik diberikan jika infeksi disebabkan bakteri.\n"
            "5. Konsultasi dokter THT jika gejala berlanjut >10 hari."
        ),
    },
    "P03": {
        "nama"   : "Sinusitis Frontalis",                                                   # Infeksi sinus dahi
        "gejala" : {"G37", "G12", "G27", "G17", "G33", "G36", "G21", "G26"},
        "solusi" : (
            "1. Istirahat dan hindari posisi membungkuk yang memperparah sakit.\n"
            "2. Gunakan obat tetes hidung atau semprotan salin.\n"
            "3. Minum banyak cairan untuk mengencerkan lendir.\n"
            "4. Konsumsi antihistamin jika dipicu alergi.\n"
            "5. Segera ke dokter jika nyeri dahi sangat hebat atau demam tinggi."
        ),
    },
    "P04": {
        "nama"   : "Sinusitis Etmoidalis",                                                  # Infeksi sinus etmoid (antara mata)
        "gejala" : {"G37", "G12", "G27", "G17", "G33", "G36", "G21", "G30", "G13", "G26"},
        "solusi" : (
            "1. Gunakan semprotan kortikosteroid nasal untuk mengurangi inflamasi.\n"
            "2. Kompres hangat di area hidung dan sekitar mata.\n"
            "3. Hindari paparan alergen seperti debu dan asap rokok.\n"
            "4. Lakukan nebulisasi untuk membersihkan saluran hidung.\n"
            "5. Operasi endoskopi sinus dipertimbangkan pada kasus kronis."
        ),
    },
    "P05": {
        "nama"   : "Sinusitis Sfenoidalis",                                                 # Infeksi sinus sfenoid (paling dalam)
        "gejala" : {"G37", "G12", "G27", "G17", "G33", "G36", "G29", "G07"},
        "solusi" : (
            "1. Segera konsultasi dokter THT karena letaknya dekat otak.\n"
            "2. Terapi antibiotik jangka panjang sesuai resep dokter.\n"
            "3. Hindari penerbangan dan menyelam saat dalam pengobatan.\n"
            "4. Gunakan dekongestan untuk membuka saluran sinus.\n"
            "5. Tindakan bedah mungkin diperlukan jika tidak merespons obat."
        ),
    },
    "P06": {
        "nama"   : "Abses Peritonsiler",                                                    # Nanah di sekitar amandel
        "gejala" : {"G37", "G12", "G06", "G15", "G02", "G29", "G10"},
        "solusi" : (
            "1. Segera ke IGD atau dokter THT — ini kondisi darurat.\n"
            "2. Drainase abses dilakukan oleh dokter dengan jarum/insisi.\n"
            "3. Antibiotik intravena (infus) diberikan di rumah sakit.\n"
            "4. Pemberian obat pereda nyeri kuat selama perawatan.\n"
            "5. Tonsilektomi direncanakan setelah infeksi sembuh total."
        ),
    },
    "P07": {
        "nama"   : "Faringitis",                                                            # Radang tenggorokan
        "gejala" : {"G37", "G05", "G06", "G07", "G15"},
        "solusi" : (
            "1. Istirahat suara — kurangi bicara selama pemulihan.\n"
            "2. Kumur air garam hangat 3-4 kali sehari.\n"
            "3. Konsumsi minuman hangat seperti teh madu jahe.\n"
            "4. Antibiotik hanya diberikan jika penyebabnya bakteri streptokokus.\n"
            "5. Hindari merokok dan paparan asap yang mengiritasi tenggorokan."
        ),
    },
    "P08": {
        "nama"   : "Kanker Laring",                                                         # Kanker pita suara/kotak suara
        "gejala" : {"G05", "G27", "G06", "G15", "G02", "G19", "G01"},
        "solusi" : (
            "1. Segera konsultasi ke dokter spesialis THT-KL atau onkologi.\n"
            "2. Biopsi diperlukan untuk memastikan diagnosis kanker.\n"
            "3. Terapi utama: pembedahan, radioterapi, atau kemoterapi.\n"
            "4. Jika pita suara terdampak, terapi wicara mungkin dibutuhkan.\n"
            "5. Hentikan merokok dan konsumsi alkohol segera."
        ),
    },
    "P09": {
        "nama"   : "Deviasi Septum",                                                        # Bengkoknya sekat hidung
        "gejala" : {"G37", "G17", "G20", "G08", "G18", "G25"},
        "solusi" : (
            "1. Gunakan semprotan kortikosteroid nasal untuk mengurangi gejala.\n"
            "2. Antihistamin membantu jika ada komponen alergi.\n"
            "3. Strip hidung (nasal strip) dapat membantu saat tidur.\n"
            "4. Operasi septoplasty adalah solusi permanen untuk memperbaiki septum.\n"
            "5. Hindari olahraga kontak fisik yang berisiko benturan hidung."
        ),
    },
    "P10": {
        "nama"   : "Laringitis",                                                            # Radang pita suara
        "gejala" : {"G37", "G05", "G15", "G16", "G32"},
        "solusi" : (
            "1. Istirahatkan suara sepenuhnya selama 2-3 hari.\n"
            "2. Hirup uap air hangat untuk melembabkan pita suara.\n"
            "3. Minum banyak air putih hangat, hindari minuman dingin.\n"
            "4. Hindari berbisik — berbisik justru memperberat ketegangan pita suara.\n"
            "5. Konsultasi dokter jika suara serak berlangsung lebih dari 2 minggu."
        ),
    },
    "P11": {
        "nama"   : "Kanker Leher & Kepala",                                                 # Kanker di area leher dan kepala
        "gejala" : {"G05", "G22", "G08", "G28", "G03", "G11"},
        "solusi" : (
            "1. Segera periksakan diri ke dokter spesialis onkologi kepala leher.\n"
            "2. Pemeriksaan biopsi dan pencitraan (CT Scan/MRI) diperlukan.\n"
            "3. Penanganan meliputi operasi, radioterapi, dan/atau kemoterapi.\n"
            "4. Dukungan nutrisi dan terapi psikologis sangat penting.\n"
            "5. Rutin kontrol ke dokter untuk pemantauan perkembangan."
        ),
    },
    "P12": {
        "nama"   : "Otitis Media Akut",                                                     # Infeksi telinga tengah akut
        "gejala" : {"G37", "G20", "G35", "G31"},
        "solusi" : (
            "1. Konsultasi dokter THT untuk pemeriksaan gendang telinga.\n"
            "2. Antibiotik diberikan jika penyebabnya infeksi bakteri.\n"
            "3. Obat tetes telinga analgesik untuk meredakan nyeri.\n"
            "4. Jangan memasukkan benda apapun ke dalam telinga.\n"
            "5. Miringotomi (insisi gendang telinga) dilakukan pada kasus berat."
        ),
    },
    "P13": {
        "nama"   : "Contact Ulcers",                                                        # Luka pada pita suara akibat benturan
        "gejala" : {"G05", "G02"},
        "solusi" : (
            "1. Istirahat total pada suara selama beberapa minggu.\n"
            "2. Terapi refluks jika GERD menjadi penyebab.\n"
            "3. Terapi wicara dengan ahli speech-language pathologist.\n"
            "4. Hindari berdehem keras dan batuk yang tidak perlu.\n"
            "5. Kontrol ke dokter secara berkala untuk memantau penyembuhan."
        ),
    },
    "P14": {
        "nama"   : "Abses Parafaringeal",                                                   # Abses di ruang sekitar faring
        "gejala" : {"G05", "G16"},
        "solusi" : (
            "1. Ini kondisi darurat — segera ke IGD rumah sakit.\n"
            "2. Drainase bedah wajib dilakukan untuk mengeluarkan nanah.\n"
            "3. Antibiotik intravena dosis tinggi selama perawatan.\n"
            "4. Pemantauan jalan napas ketat karena risiko penyumbatan.\n"
            "5. Rawat inap di ICU mungkin diperlukan pada kasus berat."
        ),
    },
    "P15": {
        "nama"   : "Barotitis Media",                                                       # Cedera telinga akibat perbedaan tekanan
        "gejala" : {"G12", "G20"},
        "solusi" : (
            "1. Lakukan manuver Valsalva: tutup hidung, tutup mulut, tiup perlahan.\n"
            "2. Kunyah permen karet atau menelan ludah saat tekanan berubah.\n"
            "3. Gunakan dekongestan sebelum penerbangan jika hidung tersumbat.\n"
            "4. Hindari menyelam atau naik pesawat saat sedang pilek.\n"
            "5. Konsultasi dokter THT jika nyeri berlanjut setelah pendaratan."
        ),
    },
    "P16": {
        "nama"   : "Kanker Nasofaring",                                                     # Kanker di bagian belakang hidung
        "gejala" : {"G17", "G08"},
        "solusi" : (
            "1. Segera konsultasi ke dokter spesialis onkologi atau THT-KL.\n"
            "2. Biopsi nasofaring diperlukan untuk konfirmasi diagnosis.\n"
            "3. Radioterapi adalah terapi utama untuk kanker nasofaring.\n"
            "4. Kemoterapi sering dikombinasikan dengan radioterapi.\n"
            "5. Pemeriksaan virus EBV (Epstein-Barr) perlu dilakukan."
        ),
    },
    "P17": {
        "nama"   : "Kanker Tonsil",                                                         # Kanker pada amandel
        "gejala" : {"G06", "G29"},
        "solusi" : (
            "1. Segera periksakan ke dokter THT-KL atau onkologi.\n"
            "2. Biopsi tonsil diperlukan untuk memastikan jenis kanker.\n"
            "3. Operasi pengangkatan tonsil dan kelenjar getah bening.\n"
            "4. Radioterapi dan kemoterapi sebagai terapi adjuvan.\n"
            "5. Pemeriksaan HPV perlu dilakukan karena sering terkait."
        ),
    },
    "P18": {
        "nama"   : "Neuronitis Vestibularis",                                               # Infeksi saraf keseimbangan
        "gejala" : {"G35", "G24"},
        "solusi" : (
            "1. Istirahat total di tempat tidur selama fase akut vertigo.\n"
            "2. Obat antiemetik dan antivertigo diberikan dokter.\n"
            "3. Rehabilitasi vestibular (latihan keseimbangan) setelah akut.\n"
            "4. Hindari gerakan kepala tiba-tiba yang memicu pusing.\n"
            "5. Kortikosteroid diberikan pada fase awal untuk mempercepat pemulihan."
        ),
    },
    "P19": {
        "nama"   : "Meniere",                                                               # Gangguan telinga dalam kronis
        "gejala" : {"G20", "G35", "G14", "G04"},
        "solusi" : (
            "1. Batasi konsumsi garam (<2g/hari) untuk mengurangi tekanan cairan.\n"
            "2. Hindari kafein, alkohol, dan nikotin yang memperburuk gejala.\n"
            "3. Obat diuretik dapat membantu mengurangi cairan di telinga.\n"
            "4. Terapi rehabilitasi vestibular untuk melatih keseimbangan.\n"
            "5. Injeksi gentamisin atau operasi pada kasus berat yang tidak respons obat."
        ),
    },
    "P20": {
        "nama"   : "Tumor Saraf Pendengaran",                                               # Tumor jinak pada saraf VIII
        "gejala" : {"G12", "G34", "G23"},
        "solusi" : (
            "1. Konsultasi segera ke dokter spesialis saraf dan THT.\n"
            "2. MRI kepala dengan kontras untuk memvisualisasikan tumor.\n"
            "3. Pilihan terapi: observasi (tumor kecil), radiosurgery, atau operasi.\n"
            "4. Rehabilitasi pendengaran dan keseimbangan pasca terapi.\n"
            "5. Pemantauan rutin dengan MRI setiap 6-12 bulan."
        ),
    },
    "P21": {
        "nama"   : "Kanker Leher Metastatik",                                               # Kanker yang menyebar ke kelenjar leher
        "gejala" : {"G29"},
        "solusi" : (
            "1. Segera ke dokter onkologi untuk identifikasi sumber primer kanker.\n"
            "2. Biopsi kelenjar getah bening leher wajib dilakukan.\n"
            "3. Pencitraan lengkap (CT Scan, PET Scan) untuk menentukan stadium.\n"
            "4. Terapi disesuaikan berdasarkan sumber kanker primer.\n"
            "5. Operasi diseksi leher mungkin diindikasikan untuk mengangkat kelenjar."
        ),
    },
    "P22": {
        "nama"   : "Otosklerosis",                                                          # Pertumbuhan tulang abnormal di telinga tengah
        "gejala" : {"G34", "G09"},
        "solusi" : (
            "1. Konsultasi dokter THT untuk pemeriksaan audiologi lengkap.\n"
            "2. Alat bantu dengar sebagai solusi non-bedah.\n"
            "3. Suplemen fluorida dapat memperlambat progresivitas.\n"
            "4. Operasi stapedektomi untuk mengganti tulang stapedius yang kaku.\n"
            "5. Hindari lingkungan bising yang dapat mempercepat penurunan pendengaran."
        ),
    },
    "P23": {
        "nama"   : "Vertigo Postural",                                                     # Pusing saat perubahan posisi kepala
        "gejala" : {"G24"},
        "solusi" : (
            "1. Lakukan manuver Epley untuk memindahkan debris di telinga.\n"
            "2. Hindari gerakan kepala mendadak ke atas atau ke samping.\n"
            "3. Latihan Brandt-Daroff setiap hari untuk melatih keseimbangan.\n"
            "4. Tidur dengan kepala sedikit lebih tinggi dari badan.\n"
            "5. Konsultasi dokter THT jika vertigo tidak membaik dalam 2 minggu."
        ),
    },
}


# ==============================================================
# DAFTAR GEJALA, pemetaan kode gejala ke deskripsi teks yang ditampilkan ke user
# ==============================================================
DAFTAR_GEJALA = {
    "G01" : "Nafas abnormal",
    "G02" : "Suara serak",
    "G03" : "Perubahan kulit",
    "G04" : "Telinga penuh",
    "G05" : "Nyeri bicara / menelan",
    "G06" : "Nyeri tenggorokan",
    "G07" : "Nyeri leher",
    "G08" : "Pendarahan hidung",
    "G09" : "Telinga berdenging",
    "G10" : "Air liur menetes",
    "G11" : "Perubahan suara",
    "G12" : "Sakit kepala",
    "G13" : "Nyeri pinggir hidung",
    "G14" : "Serangan vertigo",
    "G15" : "Getah bening (kelenjar bengkak)",
    "G16" : "Leher bengkak",
    "G17" : "Hidung tersumbat",
    "G18" : "Infeksi sinus",
    "G19" : "Berat badan turun",
    "G20" : "Nyeri telinga",
    "G21" : "Selaput lendir merah",
    "G22" : "Benjolan leher",
    "G23" : "Tubuh tak seimbang",
    "G24" : "Bola mata bergerak (nistagmus)",
    "G25" : "Nyeri wajah",
    "G26" : "Dahi sakit",
    "G27" : "Batuk",
    "G28" : "Tumbuh di mulut",
    "G29" : "Benjolan di leher",
    "G30" : "Nyeri antara mata",
    "G31" : "Radang gendang telinga",
    "G32" : "Tenggorokan gatal",
    "G33" : "Hidung meler",
    "G34" : "Tuli / gangguan pendengaran",
    "G35" : "Mual / muntah",
    "G36" : "Letih / lesu",
    "G37" : "Demam",
}


# ==============================================================
# MESIN INFERENSI untuk mencocokkan gejala user dengan setiap rule di knowledge base
# ==============================================================
def inferensi(gejala_user: set) -> list:
    """
    Menerima set kode gejala dari user.
    Mengembalikan list hasil diagnosa diurutkan skor tertinggi ke terendah.
    Skor = (gejala cocok / total gejala rule) x 100%.
    """
    hasil = []                                                      # Menampung semua hasil yang cocok
    for kode_p, data in KNOWLEDGE_BASE.items():                     # Loop tiap penyakit di knowledge base
        gejala_rule  = data["gejala"]                               # Set gejala yang memiliki penyakit ini
        cocok        = gejala_user & gejala_rule                    # Irisan (gejala yang sama-sama ada)
        jumlah_cocok = len(cocok)                                   # Menghitung gejala yang cocok
        if jumlah_cocok == 0:                                       # Jika tidak ada yang cocok maka akan dilewati
            continue
        skor = (jumlah_cocok / len(gejala_rule)) * 100              # Menghitung persentase kecocokan
        hasil.append({
            "kode"       : kode_p,                                  # Kode penyakit
            "nama"       : data["nama"],                            # Nama penyakit
            "solusi"     : data["solusi"],                          # Solusi
            "cocok"      : cocok,                                   # Set gejala yang cocok
            "jumlah"     : jumlah_cocok,                            # Jumlah gejala cocok
            "total_rule" : len(gejala_rule),                        # Total gejala dalam rule
            "skor"       : skor,                                    # Persentase kecocokan
        })
    hasil.sort(key=lambda x: x["skor"], reverse=True)               # Mengurutkan skor tertinggi di depan
    return hasil

def tingkat_kepercayaan(skor: float) -> str:                        # Convert skor numerik ke label kepercayaan 
    if skor >= 75:   return "SANGAT TINGGI"                         # ≥75%, sangat yakin
    elif skor >= 50: return "TINGGI"                                # 50–74%, cukup yakin
    elif skor >= 25: return "SEDANG"                                # 25–49%, agak yakin
    else:            return "RENDAH"                                # <25%, kurang yakin

def warna_kepercayaan(skor: float) -> str:                          # Konversi skor ke warna teks untuk tampilan GUI
    if skor >= 75:   return "#27ae60"                             # Hijau tua, sangat tinggi
    elif skor >= 50: return "#2980b9"                             # Biru, tinggi
    elif skor >= 25: return "#f39c12"                             # Oranye, sedang
    else:            return "#e74c3c"                             # Merah, rendah


# ==============================================================
# KELAS APLIKASI (menggunakan tkinter untuk membuat GUI)
# ==============================================================
class AplikasiSistemPakarTHT:

    # Warna & font yang dipakai di seluruh aplikasi
    WARNA_BG        = "#f0f4f8"                                   # Warna latar belakang utama (abu muda)
    WARNA_HEADER    = "#1a3c5e"                                   # Biru tua untuk header
    WARNA_PANEL     = "#ffffff"                                   # Putih untuk panel
    WARNA_BTN_DIAG  = "#1a3c5e"                                   # Biru tua untuk tombol diagnosa
    WARNA_BTN_RESET = "#7f8c8d"                                   # Abu untuk tombol reset
    WARNA_AKSEN     = "#2980b9"                                   # Biru cerah untuk aksen judul
    FONT_JUDUL      = ("Segoe UI", 14, "bold")                      # Font judul aplikasi
    FONT_SUBJUDUL   = ("Segoe UI", 10, "bold")                      # Font subjudul panel
    FONT_NORMAL     = ("Segoe UI", 9)                               # Font teks biasa
    FONT_KODE       = ("Courier New", 9)                            # Font monospace untuk kode gejala
    FONT_HASIL      = ("Segoe UI", 10, "bold")                      # Font nama penyakit di hasil

    def __init__(self, root: tk.Tk):
        self.root = root                                            # Menyimpan referensi window utama
        self.root.title("Sistem Pakar Diagnosa Penyakit THT")       # Judul window
        self.root.geometry("1100x700")                              # Ukuran awal window
        self.root.configure(bg=self.WARNA_BG)                       # Warna latar window
        self.root.resizable(True, True)                             # Window bisa diubah ukurannya

        self.var_gejala = {}                                        # Dictionary untuk menyimpan status checkbox gejala (kode gejala -> BooleanVar)

        self._bangun_header()                                       # Buat bagian header atas
        self._bangun_konten()                                       # Buat panel kiri + kanan
        self._bangun_footer()                                       # Buat bagian bawah (tombol aksi)

    # HEADER berisi judul dan info program
    def _bangun_header(self):
        frame = tk.Frame(self.root, bg=self.WARNA_HEADER, pady=12)  # Frame berwarna biru tua
        frame.pack(fill=tk.X)                                       # Frame dapat disesuaikan lebar windownya

        # Baris judul utama
        tk.Label(
            frame,
            text="SISTEM PAKAR DIAGNOSA PENYAKIT THT",             
            font=("Segoe UI", 16, "bold"),                         
            bg=self.WARNA_HEADER, fg="white"                        
        ).pack()


    # KONTEN UTAMA, panel kiri (gejala) dan panel kanan (hasil)
    def _bangun_konten(self):
        frame_konten = tk.Frame(self.root, bg=self.WARNA_BG)                # Container utama konten
        frame_konten.pack(fill=tk.BOTH, expand=True, padx=12, pady=(10, 0)) # Isi konten dapat mengisi ruang yang tersedia

        self._bangun_panel_kiri(frame_konten)                               # Panel daftar gejala
        self._bangun_panel_kanan(frame_konten)                              # Panel hasil diagnosa

    # PANEL KIRI berisi daftar semua gejala sebagai checkbox
    def _bangun_panel_kiri(self, parent):
        # Frame luar panel kiri
        frame_kiri = tk.Frame(parent, bg=self.WARNA_PANEL, bd=1, relief=tk.SOLID)   # Bingkai putih dengan border solid
        frame_kiri.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 6))      # Panel kiri tetap di kiri, tidak mengisi ruang, dengan padding kanan untuk jarak ke panel kanan
        frame_kiri.configure(width=430)                                             # Lebar tetap untuk panel kiri agar tidak terlalu sempit saat window diperbesar
        frame_kiri.pack_propagate(False)                            #               # Berguna untuk mencegah frame menyusut mengikuti isi

        # Judul panel kiri
        tk.Label(
            frame_kiri,
            text="Pilih Gejala yang Dialami",
            font=self.FONT_SUBJUDUL,
            bg=self.WARNA_AKSEN, fg="white",
            pady=7
        ).pack(fill=tk.X)

        # Sub-instruksi
        tk.Label(
            frame_kiri,
            text="Centang semua gejala yang sesuai, lalu klik Diagnosa.",
            font=("Segoe UI", 8),
            bg="#eaf2fb", fg="#555555",
            pady=4
        ).pack(fill=tk.X, padx=8)

        # Area scrollable untuk daftar checkbox gejala
        canvas  = tk.Canvas(frame_kiri, bg=self.WARNA_PANEL, highlightthickness=0)          # Canvas untuk membuat area scrollable, tanpa border highlight
        scrollbar = ttk.Scrollbar(frame_kiri, orient=tk.VERTICAL, command=canvas.yview)     # Scrollbar vertikal yang terhubung ke canvas
        frame_scroll = tk.Frame(canvas, bg=self.WARNA_PANEL)                                # Frame di dalam canvas

        # Perbarui area scroll saat ukuran konten berubah
        frame_scroll.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=frame_scroll, anchor="nw")  # Letakkan frame di canvas
        canvas.configure(yscrollcommand=scrollbar.set)                  # Hubungkan scrollbar ke canvas

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)                        # Scrollbar di kanan
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)            # Canvas mengisi sisa ruang

        # Tambahkan scroll dengan roda mouse
        canvas.bind_all("<MouseWheel>",                                             # Bind event scroll mouse ke canvas
            lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))      # Scroll vertikal sesuai arah scroll mouse (e.delta positif untuk scroll ke atas, negatif untuk ke bawah)

        # Buat satu checkbox untuk tiap gejala
        for kode, deskripsi in DAFTAR_GEJALA.items():
            var = tk.BooleanVar(value=False)                        # Status awal checkboxt idak dicentang
            self.var_gejala[kode] = var                             # Simpan variabel BooleanVar untuk kode gejala ini agar bisa diakses saat diagnosa

            frame_item = tk.Frame(frame_scroll, bg=self.WARNA_PANEL) # Frame tiap baris gejala
            frame_item.pack(fill=tk.X, padx=8, pady=1)

            # Label kode gejala (G01, G02, ...)
            tk.Label(
                frame_item,
                text=f"[{kode}]",
                font=self.FONT_KODE,
                bg=self.WARNA_PANEL, fg="#7f8c8d",
                width=6, anchor="w"
            ).pack(side=tk.LEFT)

            # Checkbox dengan teks deskripsi gejala
            cb = tk.Checkbutton(
                frame_item,
                text=deskripsi,
                variable=var,
                font=self.FONT_NORMAL,
                bg=self.WARNA_PANEL,
                activebackground="#eaf2fb",
                anchor="w",
                wraplength=340                                      # Batas lebar teks sebelum wrap
            )
            cb.pack(side=tk.LEFT, fill=tk.X, expand=True)

    # PANEL KANAN, area tampilan hasil diagnosa
    def _bangun_panel_kanan(self, parent):                                          # Panel kanan untuk menampilkan hasil diagnosa, dengan area scroll jika hasilnya banyak
        frame_kanan = tk.Frame(parent, bg=self.WARNA_PANEL, bd=1, relief=tk.SOLID)  # Bingkai putih dengan border solid
        frame_kanan.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)                   # Panel kanan mengisi sisa ruang yang tersedia

        # Judul panel kanan
        tk.Label(
            frame_kanan,
            text="Hasil Diagnosa",
            font=self.FONT_SUBJUDUL,
            bg=self.WARNA_AKSEN, fg="white",
            pady=7
        ).pack(fill=tk.X)

        # Frame scrollable untuk hasil
        frame_scroll_hasil = tk.Frame(frame_kanan, bg=self.WARNA_PANEL)
        frame_scroll_hasil.pack(fill=tk.BOTH, expand=True)

        # Canvas dan scrollbar untuk area hasil
        self.canvas_hasil = tk.Canvas(frame_scroll_hasil, bg=self.WARNA_PANEL, highlightthickness=0)
        scrollbar_hasil = ttk.Scrollbar(frame_scroll_hasil, orient=tk.VERTICAL,
                                         command=self.canvas_hasil.yview)

        self.frame_hasil = tk.Frame(self.canvas_hasil, bg=self.WARNA_PANEL)             # Frame isi hasil
        self.frame_hasil.bind(
            "<Configure>",
            lambda e: self.canvas_hasil.configure(scrollregion=self.canvas_hasil.bbox("all"))
        )

        self.canvas_hasil.create_window((0, 0), window=self.frame_hasil, anchor="nw")   # Meletakkan frame hasil di canvas
        self.canvas_hasil.configure(yscrollcommand=scrollbar_hasil.set)                 # Hubungkan scrollbar ke canvas hasil

        scrollbar_hasil.pack(side=tk.RIGHT, fill=tk.Y)                                  # Scrollbar di kanan area hasil
        self.canvas_hasil.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)                 # Canvas hasil mengisi ruang yang tersedia

        # Pesan placeholder saat belum ada diagnosa
        self._tampilkan_placeholder()

    def _tampilkan_placeholder(self):                                                   # menampilkan pesan sebelum diagnosa dijalankan
        for w in self.frame_hasil.winfo_children():                                     
            w.destroy()                                                                 # Bersihkan panel hasil sebelum menampilkan placeholder

        tk.Label(                                                                       
            self.frame_hasil,
            text="Centang gejala di sebelah kiri, lalu klik tombol Diagnosa.",          # Pesan instruksi
            font=("Segoe UI", 11),
            bg=self.WARNA_PANEL, fg="#aab7c4",
            justify=tk.CENTER
        ).pack(expand=True, pady=60)                                                    # Menggunakan expand untuk menempatkan label di tengah vertikal, dengan padding atas dan bawah untuk memberikan ruang

    # FOOTER, merupakan tombol aksi (Diagnosa & Reset)
    def _bangun_footer(self):                                                           # Bagian bawah dengan tombol Diagnosa dan Reset, serta label info
        frame_footer = tk.Frame(self.root, bg=self.WARNA_BG, pady=10)
        frame_footer.pack(fill=tk.X, padx=12)

        # Tombol Diagnosa
        tk.Button(
            frame_footer,
            text="DIAGNOSA",
            font=("Segoe UI", 11, "bold"),
            bg=self.WARNA_BTN_DIAG, fg="white",
            activebackground="#154360",
            padx=24, pady=8,
            relief=tk.FLAT, cursor="hand2",
            command=self._jalankan_diagnosa                                             # Fungsi yang dipanggil saat klik
        ).pack(side=tk.LEFT, padx=(0, 10))

        # Tombol Reset
        tk.Button(
            frame_footer,
            text="RESET",
            font=("Segoe UI", 11, "bold"),
            bg=self.WARNA_BTN_RESET, fg="white",
            activebackground="#626567",
            padx=24, pady=8,
            relief=tk.FLAT, cursor="hand2",
            command=self._reset_form                                                    # Fungsi yang dipanggil saat klik
        ).pack(side=tk.LEFT)

        # Label info di sisi kanan footer
        tk.Label(
            frame_footer,
            text="* Hasil diagnosa bukan pengganti konsultasi medis profesional.",
            font=("Segoe UI", 8, "italic"),
            bg=self.WARNA_BG, fg="#aab7c4"
        ).pack(side=tk.RIGHT)

    # LOGIKA DIAGNOSA, mengumpulkan gejala yang dicentang lalu menjalankan inferensi, dan tampilkan
    def _jalankan_diagnosa(self):                               # Mengumpulkan semua kode gejala yang dicentang user
        gejala_user = {kode for kode, var in self.var_gejala.items() if var.get()}

        # Memastikan user mencentang minimal satu gejala
        if not gejala_user:
            messagebox.showwarning(
                "Gejala Kosong",
                "Harap centang minimal satu gejala sebelum menjalankan diagnosa."
            )
            return

        hasil = inferensi(gejala_user)                             # Menjalankan mesin inferensi
        self._tampilkan_hasil(hasil, gejala_user)                  # Menampilkan hasilnya di panel kanan

    def _tampilkan_hasil(self, hasil: list, gejala_user: set):      # Render hasil diagnosa ke dalam panel kanan secara dinamis
        for w in self.frame_hasil.winfo_children():                 # Bersihkan panel hasil sebelumnya
            w.destroy()

        # Ringkasan gejala yang dipilih
        frame_ringkasan = tk.Frame(self.frame_hasil, bg="#eaf2fb", bd=0)
        frame_ringkasan.pack(fill=tk.X, padx=10, pady=(10, 4))

        tk.Label(
            frame_ringkasan,
            text=f"Gejala yang dipilih: {len(gejala_user)} gejala",
            font=("Segoe UI", 9, "bold"),
            bg="#eaf2fb", fg="#1a3c5e"
        ).pack(anchor="w", padx=8, pady=(6, 2))

        # Menampilkan kode dan nama tiap gejala yang dipilih
        teks_gejala = "  ·  ".join(
            f"[{g}] {DAFTAR_GEJALA[g]}" for g in sorted(gejala_user)
        )
        tk.Label(
            frame_ringkasan,
            text=teks_gejala,
            font=("Segoe UI", 8),
            bg="#eaf2fb", fg="#555",
            wraplength=580, justify=tk.LEFT
        ).pack(anchor="w", padx=8, pady=(0, 6))

        # Jika tidak ada penyakit yang cocok
        if not hasil:
            tk.Label(
                self.frame_hasil,
                text="Tidak ditemukan penyakit yang cocok.\nCoba tambahkan gejala lain yang dirasakan\natau konsultasikan langsung ke dokter THT.",
                font=("Segoe UI", 10),
                bg=self.WARNA_PANEL, fg="#c0392b",
                justify=tk.CENTER
            ).pack(pady=30)
            return

        # Menampilkan setiap hasil diagnosa 
        for i, item in enumerate(hasil, start=1):
            label_conf   = tingkat_kepercayaan(item["skor"])        # Label kepercayaan teks
            warna_conf   = warna_kepercayaan(item["skor"])          # Warna sesuai level kepercayaan

            # Frame kartu satu penyakit
            frame_kartu = tk.Frame(
                self.frame_hasil, bg="white",
                bd=1, relief=tk.SOLID
            )
            frame_kartu.pack(fill=tk.X, padx=10, pady=5)

            # Header kartu berisi nomor, nama penyakit, skor
            frame_head = tk.Frame(frame_kartu, bg="#dce8f5")
            frame_head.pack(fill=tk.X)

            tk.Label(
                frame_head,
                text=f"  #{i}  {item['nama']}",
                font=self.FONT_HASIL,
                bg="#dce8f5", fg="#1a3c5e",
                anchor="w"
            ).pack(side=tk.LEFT, padx=4, pady=5)

            tk.Label(
                frame_head,
                text=f"{item['skor']:.1f}%  {label_conf}  ",
                font=("Segoe UI", 9, "bold"),
                bg="#dce8f5", fg=warna_conf
            ).pack(side=tk.RIGHT, pady=5)

            # Detail berisi rasio kecocokan & kode gejala cocok
            frame_detail = tk.Frame(frame_kartu, bg="#f7fbff")
            frame_detail.pack(fill=tk.X, padx=8, pady=4)

            tk.Label(
                frame_detail,
                text=f"Gejala Cocok: {item['jumlah']} dari {item['total_rule']} gejala rule",
                font=("Segoe UI", 8),
                bg="#f7fbff", fg="#7f8c8d"
            ).pack(anchor="w")

            gejala_cocok_str = ", ".join(
                f"[{g}] {DAFTAR_GEJALA[g]}" for g in sorted(item["cocok"])
            )
            tk.Label(
                frame_detail,
                text=gejala_cocok_str,
                font=("Segoe UI", 8),
                bg="#f7fbff", fg="#2c3e50",
                wraplength=580, justify=tk.LEFT
            ).pack(anchor="w", pady=(0, 2))

            # Solusi yang disarankan 
            tk.Label(
                frame_kartu,
                text="Solusi yang Disarankan:",
                font=("Segoe UI", 9, "bold"),
                bg="white", fg="#1a3c5e",
                anchor="w"
            ).pack(fill=tk.X, padx=8, pady=(4, 0))

            tk.Label(
                frame_kartu,
                text=item["solusi"],
                font=("Segoe UI", 9),
                bg="white", fg="#2c3e50",
                justify=tk.LEFT, anchor="w",
                wraplength=600
            ).pack(anchor="w", padx=16, pady=(2, 8))

        # Catatan tambahan
        tk.Label(
            self.frame_hasil,
            text="* Diagnosa diurutkan dari kemungkinan tertinggi ke terendah. "
                 "Segera konsultasikan ke dokter THT jika gejala berlanjut.",
            font=("Segoe UI", 8, "italic"),
            bg=self.WARNA_PANEL, fg="#aab7c4",
            wraplength=620, justify=tk.LEFT
        ).pack(anchor="w", padx=10, pady=(4, 12))

        # Scroll ke atas setelah hasil ditampilkan
        self.canvas_hasil.yview_moveto(0)

    # RESET artinya menghapus semua centang dan membersihkan panel hasil
    def _reset_form(self):
        for var in self.var_gejala.values():                        # Loop semua BooleanVar checkbox
            var.set(False)                                          # Mengembalikan kondisi semua checkbox menjadi tidak dicentang
        self._tampilkan_placeholder()                               # Mengembalikan pesan awal di panel hasil


# ==============================================================
# ENTRY POINT,sebagai titik awal menjalankan aplikasi GUI
# ==============================================================
if __name__ == "__main__":
    root = tk.Tk()                                                  # Membuat window utama tkinter
    app  = AplikasiSistemPakarTHT(root)                             # Menginisialisasi aplikasi
    root.mainloop()                                                 # Memulai event loop GUI