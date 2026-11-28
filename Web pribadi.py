"""
Generator website biodata bertema God of War 3 (versi portal + Materi + efek darah).
Cara pakai:
  1. Taruh file ini dan foto kamu di folder yang sama.
  2. Edit bagian "DATA KAMU" di bawah.
  3. Jalankan:  python biodata.py
  Website akan dibuat (index.html) lalu terbuka otomatis di browser.
Tidak perlu install apa-apa (hanya library bawaan Python).
"""

import html
import json
import webbrowser
from pathlib import Path

# ============================================================
#                       DATA KAMU
# ============================================================
NAMA = "Farel Widiyanto"
STATUS = "MAHASISWA BARU SISTEM INFORMASI"
MOTTO = "Dari mahasiswa baru menjadi pembangun sistem. Perjalanan ini baru dimulai."
FOTO = "foto.jpg.jpg"  # nama file foto, harus di folder yang sama

DATA_DIRI = {
    "Nama": "Farel Widiyanto",
    "Jurusan": "Sistem Informasi (Mahasiswa Baru)",
    "Kampus": "Universitas Tanjungpura",
    "Asal": "Pontianak",
    "Hobi": "Ngoding, Basket, Desain,",
}

TENTANG = (
    "Saya adalah mahasiswa baru Sistem Informasi yang suka membuat sesuatu dari nol: "
    "aplikasi, tampilan, dan solusi untuk masalah sehari-hari. Saya sedang belajar "
    "menggabungkan logika pemrograman dengan desain yang nyaman dipakai untuk sehari hari."
)

# (nama skill, persen 0-100, keterangan)
SKILL = [
    ("Koding", 60, "HTML, CSS, JavaScript, dasar Python"),
    ("UI/UX Design", 65, "Wireframe, prototype, Figma"),
    ("Basis Data", 55, "MySQL, perancangan tabel dan ERD"),
    ("Analisis Sistem", 50, "Kebutuhan pengguna, diagram UML"),
    ("Kerja Tim", 90, "Komunikasi dan kolaborasi proyek"),
]

TOOLS = ["Git", "VS Code", "Figma", "Canva", "Microsoft Office"]

# MATERI PARTISI
# Bentuk: (nama partisi, [ (nomor, judul, (peran, nama pemateri), [isi...]) ])
# Jenis isi:  ("h", "subjudul")  ("p", "paragraf")  ("ul", [poin, ...])
#             ("kv", [(istilah, penjelasan), ...])  ("steps", [(langkah, penjelasan), ...])
#             ("sub", "keterangan kecil bercetak miring")
MATERI = [
    ("Partisi 1", [
        ("Materi 1", "Mengenal Organisasi HMSI FMIPA Universitas Tanjungpura", ("Pemateri", "Nabil Nur Fauzan"), [
            ("h", "1. Pengertian HMSI"),
            ("p", "HMSI (Himpunan Mahasiswa Sistem Informasi) merupakan wadah bagi mahasiswa Sistem Informasi FMIPA Universitas Tanjungpura untuk mengembangkan potensi, kreativitas, dan kemampuan berorganisasi."),
            ("kv", [("Didirikan", "23 Juli 2016"), ("Diresmikan", "22 September 2016")]),
            ("h", "2. Visi HMSI"),
            ("p", "Mewujudkan mahasiswa Sistem Informasi yang kreatif, inovatif, dan adaptif dalam mengembangkan potensi akademik maupun non-akademik."),
            ("h", "3. Misi HMSI"),
            ("p", "Menyediakan wadah bagi mahasiswa Sistem Informasi untuk menyalurkan minat dan bakat."),
            ("h", "4. Struktur Organisasi HMSI"),
            ("kv", [
                ("Badan Pengawas", "Mengawasi dan mengevaluasi organisasi."),
                ("Ketua Umum", "Memimpin dan mengoordinasikan organisasi."),
                ("Sekretaris", "Mengurus administrasi dan surat-menyurat."),
                ("Bendahara", "Mengelola keuangan organisasi."),
                ("Staff Divisi", "Menjalankan program kerja setiap divisi."),
                ("Dewan Pembimbing", "Memberikan arahan dan bimbingan."),
            ]),
        ]),
        ("Materi 2", "Budaya Kampus, Etika, dan Tanggung Jawab Akademik", ("Pemateri", "Devi Gusmita, S.Kom., M.Kom."), [
            ("h", "1. Budaya Kampus"),
            ("p", "Budaya kampus adalah kebiasaan dan perilaku mahasiswa dalam lingkungan perkuliahan yang mencakup etika, sopan santun, kedisiplinan, dan tanggung jawab."),
            ("h", "2. Pengertian Sistem Informasi"),
            ("p", "Sistem Informasi merupakan perpaduan antara manusia, data, teknologi, dan prosedur untuk mengumpulkan, mengolah, menyimpan, serta menyebarkan informasi guna membantu pengambilan keputusan."),
            ("h", "3. Prinsip Etika dalam Sistem Informasi"),
            ("p", "Ada empat prinsip utama:"),
            ("kv", [
                ("Menghindari tindakan merugikan", "Teknologi harus memberikan manfaat dan tidak merugikan pengguna."),
                ("Jujur dan dapat dipercaya", "Tidak memanipulasi data atau informasi."),
                ("Menghormati privasi", "Menjaga dan menggunakan data pribadi dengan izin."),
                ("Menjaga kerahasiaan", "Tidak menyebarkan informasi rahasia kepada pihak yang tidak berwenang."),
            ]),
            ("h", "4. Penerapan Etika sebagai Mahasiswa"),
            ("ul", [
                "Tidak melakukan plagiarisme.",
                "Menghargai pendapat orang lain.",
                "Tidak menyebarkan data pribadi.",
                "Menggunakan teknologi secara bijak.",
                "Bertanggung jawab terhadap tugas akademik.",
            ]),
        ]),
        ("Materi 3", "Esensi Pengkaderan Mahasiswa Sistem Informasi", ("Pemateri", "Syukri Ma'ram, S.Kom."), [
            ("h", "1. Pengertian Kaderisasi"),
            ("p", "Kaderisasi adalah proses pembinaan mahasiswa untuk membentuk karakter, meningkatkan kemampuan diri, serta menanamkan nilai dan tanggung jawab dalam lingkungan akademik maupun organisasi."),
            ("h", "2. Tujuan Kaderisasi"),
            ("p", "Ada lima alasan pentingnya kaderisasi:"),
            ("kv", [
                ("Pengarahan dan Orientasi", "Mengenalkan lingkungan kampus, organisasi, dan tanggung jawab mahasiswa."),
                ("Wadah Berkembang", "Mengembangkan komunikasi, kerja sama, berpikir kritis, dan kepemimpinan."),
                ("Menjaga Nilai Organisasi", "Meneruskan nilai dan budaya organisasi kepada generasi berikutnya."),
                ("Landasan Legalitas", "Berpedoman pada pedoman FMIPA Untan, buku pedoman HMSI, dan gerbang PARTISI."),
                ("Persyaratan Akademik", "Menjadi salah satu syarat untuk mendaftar seminar proposal."),
            ]),
            ("h", "3. Alur Kaderisasi PARTISI"),
            ("steps", [
                ("Orientasi", "Pengenalan lingkungan Sistem Informasi, HMSI, dan nilai kaderisasi."),
                ("Pembinaan", "Pengembangan pengetahuan, sikap, dan kemampuan mahasiswa."),
                ("Evaluasi", "Penilaian pemahaman dan perkembangan mahasiswa."),
                ("Pengukuhan", "Pengesahan bahwa mahasiswa telah menyelesaikan proses kaderisasi."),
            ]),
        ]),
    ]),
    ("Partisi 2", [
        ("Materi 1", "Public Speaking dan Teknik Komunikasi yang Efektif", ("Narasumber", "Irwansyah, S.Sos., CPSP"), [
            ("h", "1. Pengertian Public Speaking"),
            ("p", "Public speaking adalah kemampuan menyampaikan informasi, gagasan, atau pendapat secara lisan di hadapan audiens dengan jelas dan terstruktur."),
            ("h", "2. Teknik Dasar Public Speaking"),
            ("p", "Ada empat teknik utama:"),
            ("kv", [
                ("Pelafalan", "Mengucapkan kata dengan jelas dan tepat agar mudah dipahami."),
                ("Memegang Mikrofon", "Menjaga posisi dan jarak mikrofon agar suara terdengar jelas."),
                ("Intonasi", "Mengatur tinggi rendah nada suara agar tidak monoton dan lebih menarik."),
                ("Gestur Tubuh", "Menggunakan gerakan tangan, ekspresi wajah, posisi tubuh, dan kontak mata untuk mendukung komunikasi."),
            ]),
            ("h", "3. Manfaat Public Speaking bagi Mahasiswa"),
            ("ul", [
                "Meningkatkan rasa percaya diri.",
                "Memudahkan penyampaian pendapat dan ide.",
                "Membantu presentasi dan diskusi.",
                "Mengembangkan kemampuan berpikir terstruktur.",
                "Mendukung komunikasi dan koordinasi organisasi.",
            ]),
        ]),
        ("Materi 2", "Kompas Diri: Memetakan - Menentukan - Menjelajah", ("Narasumber", "Fitri Fazrika Sari, M.Psi."), [
            ("sub", "Pengembangan Diri, Pengenalan Potensi, dan Kesehatan Mental"),
            ("h", "1. Pengertian Pengembangan Diri"),
            ("p", "Pengembangan diri adalah proses mengenali, memahami, dan meningkatkan kemampuan serta potensi yang dimiliki seseorang."),
            ("h", "2. Mengenali Diri melalui Refleksi Diri"),
            ("p", "Salah satu kegiatan yang dilakukan adalah Kompas Diri, yaitu kegiatan refleksi untuk mengenali:"),
            ("ul", [
                "Ketakutan terbesar.",
                "Kekurangan dan kelebihan diri.",
                "Rasa tidak percaya diri.",
                "Hambatan yang dihadapi.",
                "Cara mengatasi permasalahan diri.",
            ]),
            ("h", "3. Pentingnya Mengenali Kondisi Psikologis"),
            ("ul", [
                "Memahami kondisi diri sendiri.",
                "Tidak membandingkan diri secara berlebihan dengan orang lain.",
                "Mengenali sumber ketakutan dan rasa tidak percaya diri.",
                "Belajar menghadapi permasalahan.",
                "Memahami batas kemampuan diri.",
            ]),
            ("h", "4. Manfaat Pengembangan Diri bagi Mahasiswa"),
            ("ul", [
                "Mengenali potensi dan kekurangan.",
                "Membangun kepercayaan diri.",
                "Mengembangkan kemampuan mental, emosional, dan sosial.",
                "Membantu mengambil keputusan.",
                "Lebih siap menghadapi tantangan perkuliahan dan organisasi.",
            ]),
        ]),
    ]),
]

# (label, teks tampilan, link)
KONTAK = [
    ("EMAIL", "farelwidiyantoanjay@gmail.com", "mailto:farelwidiyantoanjay@gmail.com"),
    ("INSTAGRAM", "@widiyanto.farel", "https://instagram.com/@widiyanto.farel"),
    ("GITHUB", "Farelwidiyantoanjay-boop", "https://github.com/farelwidiyantoanjay-boop"),
]

# Efek suara (opsional): taruh di folder "sound".
# Kalau file-nya tidak ada, website otomatis memakai suara buatan sendiri.
SUARA_MENU = "sound/menu.mp3"     # saat menu dipencet
SUARA_DARAH = "sound/darah.mp3"   # saat darah pecah

# Pendidikan (urut dari yang paling awal): (jenjang, nama sekolah/kampus, keterangan, tahun)
PENDIDIKAN = [
    ("SD", "SDN-05PTK", "Gg. Kuantan, Jl. Imam Bonjol", "2014 – 2020"),
    ("SMP", "SMPN-11PTK", "Jl. Ahmad Marzuki", "2020 – 2023"),
    ("SMA", "SMAN-10PTK", "Karya Baru", "2023 – 2026"),
    ("KULIAH", "UNIVERSITAS TANJUNGPURA", "Sistem Informasi", "2026 – seterusnya"),
]

# (id halaman, judul menu, keterangan singkat). Urutan = urutan di menu.
MENU = [
    ("beranda", "BERANDA", "Halaman utama"),
    ("tentang", "TENTANG SAYA", "Profil dan data diri"),
    ("kemampuan", "KEMAMPUAN", "Skill dan tools yang dikuasai"),
    ("materi", "MATERI", "Materi PARTISI 1 dan 2"),
    ("kontak", "HUBUNGI SAYA", "Email dan media sosial"),
]

TAHUN = 2026
# ============================================================
#            (di bawah ini tidak perlu diubah)
# ============================================================

CSS = """
:root{--ash:#120a08;--ash2:#1d100c;--blood:#9b1c13;--ember:#e0561f;--gold:#c9a55a;--marble:#ece3d2;--muted:#a89a85}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:radial-gradient(ellipse at 50% -10%,#5a120b 0%,transparent 55%),var(--ash);background-attachment:fixed;color:var(--marble);
font-family:'Cormorant Garamond',Georgia,serif;font-size:1.2rem;line-height:1.65;min-height:100vh;display:flex;flex-direction:column;overflow-x:hidden;-webkit-tap-highlight-color:transparent}
h1,h2,h3,.nav a{font-family:'Cinzel','Times New Roman',serif}
main{flex:1}
.key{height:18px;opacity:.75;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='36' height='18'%3E%3Cpath d='M0 17V1h16v12H6V6h6v4' fill='none' stroke='%23c9a55a' stroke-width='2'/%3E%3Cpath d='M20 17V1h16' fill='none' stroke='%23c9a55a' stroke-width='2'/%3E%3C/svg%3E") repeat-x center/auto 18px}

/* NAVIGASI */
.nav{position:sticky;top:0;z-index:20;display:flex;justify-content:center;gap:clamp(.5rem,3vw,2.2rem);padding:.9rem .6rem;background:rgba(18,10,8,.92);border-bottom:1px solid #3a2118;overflow-x:auto}
.nav a{position:relative;color:var(--gold);text-decoration:none;font-size:.85rem;letter-spacing:.12em;padding:.2rem .1rem;white-space:nowrap;transition:color .2s}
.nav a::after{content:"";position:absolute;left:0;right:0;bottom:-4px;height:2px;background:linear-gradient(90deg,transparent,var(--ember),transparent);transform:scaleX(0);transition:transform .35s}
.nav a:hover{color:var(--ember)}
.nav a.on{color:var(--ember);text-shadow:0 0 12px rgba(224,86,31,.7)}
.nav a.on::after,.nav a:hover::after{transform:scaleX(1)}
a:focus-visible,button:focus-visible{outline:2px solid var(--ember);outline-offset:3px}

/* HALAMAN (satu per satu, bukan scroll) */
.page:not(.active){display:none!important}
.page.active{display:block;animation:pgin .45s ease-out both}
.hero.page.active{display:flex;flex-direction:column;align-items:stretch}
@keyframes pgin{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}

/* PORTAL: lingkaran api/darah yang melebar dari titik klik */
#portal{position:fixed;inset:0;z-index:60;pointer-events:none;clip-path:circle(0px at 50% 50%);
background:radial-gradient(circle at 50% 50%,#ff8a3d 0,#e0561f 8%,#9b1c13 30%,#3a0806 65%,#120a08 100%)}

/* BERANDA */
.hero{min-height:calc(100vh - 56px);display:grid;place-items:center;text-align:center;padding:3rem 1.2rem 2rem;position:relative;overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:.8;animation:embers 7s linear infinite;
background:radial-gradient(2px 2px at 20% 80%,var(--ember),transparent),radial-gradient(2px 2px at 70% 60%,var(--ember),transparent),radial-gradient(3px 3px at 85% 85%,#ff8a3d,transparent),radial-gradient(2px 2px at 35% 40%,#ff8a3d,transparent),radial-gradient(2px 2px at 55% 90%,var(--ember),transparent)}
@keyframes embers{from{transform:translateY(40px);opacity:0}30%{opacity:.9}to{transform:translateY(-120px);opacity:0}}
.frame{width:min(260px,64vw);aspect-ratio:3/4;margin:0 auto 1.6rem;padding:8px;background:linear-gradient(145deg,var(--gold),#6b4a1c 60%,var(--gold));
clip-path:polygon(0 8%,8% 0,92% 0,100% 8%,100% 92%,92% 100%,8% 100%,0 92%);box-shadow:0 0 60px rgba(155,28,19,.7);transition:transform .15s ease-out;will-change:transform}
.frame img,.frame .ph{width:100%;height:100%;object-fit:cover;display:block;background:var(--ash2);clip-path:polygon(0 8%,8% 0,92% 0,100% 8%,100% 92%,92% 100%,8% 100%,0 92%)}
.frame .ph{display:none;place-items:center;text-align:center;padding:1rem;color:var(--muted);font-size:1rem}
.hero h1{font-weight:900;font-size:clamp(2.2rem,8vw,4.8rem);line-height:1.05;text-shadow:0 0 30px rgba(224,86,31,.55),0 3px 0 #4a0f0a}
.sub{font-family:'Cinzel',serif;color:var(--ember);letter-spacing:.2em;font-size:clamp(.8rem,2.6vw,1.05rem);margin-top:.8rem}
.tag{max-width:34ch;margin:1.1rem auto 1.8rem;color:var(--muted);font-style:italic}
.btn{display:inline-block;padding:.8rem 2rem;font-family:'Cinzel',serif;font-weight:700;letter-spacing:.14em;font-size:.9rem;color:var(--marble);text-decoration:none;
background:linear-gradient(180deg,var(--blood),#5f0f09);border:1px solid var(--gold);transition:transform .15s,box-shadow .15s}
.btn:hover{transform:translateY(-2px);box-shadow:0 0 24px rgba(224,86,31,.6)}

/* BAGIAN ISI */
section{max-width:900px;margin:0 auto;padding:3rem 1.4rem 1rem}
h2{font-size:clamp(1.5rem,5vw,2.2rem);color:var(--gold);text-align:center;letter-spacing:.1em;margin-bottom:.4rem}
.rule{width:120px;height:3px;margin:0 auto 2rem;background:linear-gradient(90deg,transparent,var(--blood),transparent)}
.data{display:grid;grid-template-columns:max-content 1fr;gap:.6rem 1.4rem;background:var(--ash2);border:1px solid #3a2118;border-left:4px solid var(--blood);padding:1.6rem}
.data dt{font-family:'Cinzel',serif;color:var(--gold);font-size:.9rem;letter-spacing:.08em;padding-top:.2rem}
.data dd{margin:0}
.about{margin-top:1.6rem}
.skills{display:grid;gap:1.3rem}
.row{display:flex;justify-content:space-between;font-family:'Cinzel',serif;font-size:.95rem;margin-bottom:.35rem}
.row span:last-child{color:var(--ember)}
.bar{height:14px;background:#000;border:1px solid var(--gold);padding:2px}
.bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#6a0f08,var(--blood),var(--ember));box-shadow:0 0 12px var(--ember);transition:width 1.6s cubic-bezier(.2,.8,.2,1)}
.skill small{display:block;color:var(--muted);margin-top:.3rem;font-size:1rem}
.chips{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin-top:2rem}
.chips span{border:1px solid var(--gold);padding:.3rem 1rem;font-family:'Cinzel',serif;font-size:.8rem;background:var(--ash2);transition:border-color .2s,color .2s,transform .2s}
.chips span:hover{border-color:var(--ember);color:var(--ember);transform:translateY(-2px)}

.edu-h{margin-top:3.4rem}
.edu{list-style:none;position:relative;padding-left:1.8rem}
.edu::before{content:"";position:absolute;left:.55rem;top:.4rem;bottom:.4rem;width:2px;background:linear-gradient(180deg,var(--ember),var(--blood),transparent)}
.edu li{position:relative;background:var(--ash2);border:1px solid #3a2118;border-left:4px solid var(--blood);padding:.9rem 1.1rem;margin-bottom:.9rem;transition:transform .2s,border-color .2s,box-shadow .2s}
.edu li::before{content:"";position:absolute;left:-1.58rem;top:1.25rem;width:12px;height:12px;border:2px solid var(--gold);background:var(--ash);transform:rotate(45deg);transition:background .2s}
.edu li:hover{transform:translateX(5px);border-left-color:var(--ember);box-shadow:0 0 22px rgba(224,86,31,.3)}
.edu li:hover::before{background:var(--ember)}
.edu .jj{display:inline-block;font-family:'Cinzel',serif;font-size:.7rem;letter-spacing:.14em;color:var(--ember);border:1px solid var(--ember);padding:.05rem .6rem}
.edu .eh{display:flex;justify-content:space-between;align-items:center;gap:.6rem;flex-wrap:wrap}
.edu .th{font-family:'Cinzel',serif;font-size:.8rem;letter-spacing:.1em;color:var(--marble)}
.edu b{display:block;font-family:'Cinzel',serif;color:var(--gold);letter-spacing:.06em;font-size:1.05rem;margin:.45rem 0 .1rem}
.edu .k{display:block;color:var(--muted);font-size:1.05rem}
.page.active .edu li{animation:rise .5s ease-out both}
.edu li:nth-child(2){animation-delay:.1s}.edu li:nth-child(3){animation-delay:.2s}.edu li:nth-child(4){animation-delay:.3s}

/* MATERI PARTISI */
.prog{margin-bottom:1.4rem}
.pl{display:flex;justify-content:space-between;font-family:'Cinzel',serif;font-size:.8rem;letter-spacing:.12em;color:var(--gold);margin-bottom:.4rem}
.pb{height:14px;background:#000;border:1px solid var(--gold);padding:2px}
.pb i{display:block;height:100%;width:0;background:linear-gradient(90deg,#6a0f08,var(--blood),var(--ember));box-shadow:0 0 12px var(--ember);transition:width .8s cubic-bezier(.2,.8,.2,1)}
.part{margin-top:1.8rem}
.pth{display:flex;align-items:baseline;gap:.8rem;font-size:1.15rem;color:var(--ember);letter-spacing:.14em;margin-bottom:.8rem;border-bottom:1px solid #3a2118;padding-bottom:.4rem}
.pth small{font-family:'Cormorant Garamond',serif;color:var(--muted);letter-spacing:0;font-size:1rem}
.mi{background:var(--ash2);border:1px solid #3a2118;border-left:4px solid var(--blood);margin-bottom:.7rem;transition:border-color .25s,box-shadow .25s}
.mi.open{border-left-color:var(--ember);box-shadow:0 6px 24px rgba(155,28,19,.3)}
.mh{width:100%;display:flex;align-items:center;gap:.9rem;padding:1rem 1.1rem;background:none;border:0;color:var(--marble);text-align:left;font:inherit;cursor:pointer}
.mn{font-family:'Cinzel',serif;font-size:.72rem;letter-spacing:.14em;color:var(--gold);border:1px solid var(--gold);padding:.1rem .55rem;white-space:nowrap}
.mj{flex:1;font-size:1.12rem;line-height:1.3}
.pm{display:block;margin-top:.3rem;font-size:.98rem;font-style:italic;color:var(--ember)}
.sb{color:var(--muted);font-style:italic;margin-bottom:.2rem}
.ck{display:none;color:var(--ember);font-size:1.1rem}
.mi.done .ck{display:block}
.chev{width:10px;height:10px;border-right:2px solid var(--ember);border-bottom:2px solid var(--ember);transform:rotate(45deg);transition:transform .3s,margin .3s;margin:0 .3rem 4px}
.mi.open .chev{transform:rotate(225deg);margin-bottom:-4px}
.mb{display:grid;grid-template-rows:0fr;visibility:hidden;transition:grid-template-rows .4s ease,visibility 0s .4s}
.mi.open .mb{grid-template-rows:1fr;visibility:visible;transition:grid-template-rows .4s ease,visibility 0s}
.mbi{overflow:hidden;min-height:0}
.mbc{padding:.2rem 1.3rem 1.3rem}
.mbc h4{font-family:'Cinzel',serif;color:var(--gold);font-size:.95rem;letter-spacing:.06em;margin:1.1rem 0 .4rem}
.mbc p{margin-bottom:.5rem}
.mbc ul{list-style:none;display:grid;gap:.35rem}
.mbc ul li{position:relative;padding-left:1.4rem}
.mbc ul li::before{content:"";position:absolute;left:.15rem;top:.6em;width:7px;height:7px;background:var(--ember);transform:rotate(45deg)}
.kv{display:grid;grid-template-columns:max-content 1fr;gap:.45rem 1.1rem;background:rgba(0,0,0,.25);border-left:3px solid var(--blood);padding:.9rem 1rem}
.kv dt{font-family:'Cinzel',serif;color:var(--ember);font-size:.85rem;letter-spacing:.06em;padding-top:.2rem}
.kv dd{margin:0}
.steps{list-style:none;counter-reset:s;display:grid;gap:.7rem}
.steps li{counter-increment:s;position:relative;padding-left:2.8rem}
.steps li::before{content:counter(s);position:absolute;left:0;top:0;width:2rem;height:2rem;display:grid;place-items:center;border:1px solid var(--gold);border-radius:50%;font-family:'Cinzel',serif;color:var(--gold);background:var(--ash)}
.steps b{display:block;font-family:'Cinzel',serif;color:var(--ember);font-size:.9rem;letter-spacing:.08em}
.read{margin-top:1.1rem;font-family:'Cinzel',serif;font-size:.75rem;letter-spacing:.12em;color:var(--gold);background:none;border:1px solid var(--gold);padding:.5rem 1rem;cursor:pointer;transition:all .2s}
.read:hover{color:var(--ember);border-color:var(--ember)}
.mi.done .read{background:linear-gradient(180deg,var(--blood),#5f0f09);color:var(--marble);border-color:var(--ember)}
@media(max-width:520px){.kv{grid-template-columns:1fr;gap:.1rem}.kv dd{margin-bottom:.6rem}}

/* KONTAK */
.contact{display:grid;gap:.8rem;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.contact a{display:block;text-align:center;padding:1rem;color:var(--marble);text-decoration:none;background:var(--ash2);border:1px solid #3a2118;border-top:3px solid var(--blood);word-break:break-word;transition:background .2s,border-color .2s,transform .2s}
.contact a b{display:block;font-family:'Cinzel',serif;color:var(--gold);font-size:.85rem;letter-spacing:.1em}
.contact a:hover{border-top-color:var(--ember);background:#2a1610;transform:translateY(-3px)}
footer{text-align:center;padding:3.5rem 1rem 2rem;color:var(--muted);font-size:1rem}
footer .key{margin-bottom:1.4rem}

.tag{min-height:3.3em}
.tag.typing::after{content:"▌";color:var(--ember);animation:blink .7s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.filters{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:center;margin-bottom:1.4rem}
.filters button{font-family:'Cinzel',serif;font-size:.75rem;letter-spacing:.1em;color:var(--gold);background:var(--ash2);border:1px solid var(--gold);padding:.35rem .9rem;transition:all .2s}
.filters button:hover{color:var(--ember);border-color:var(--ember)}
.filters button.on{background:linear-gradient(180deg,var(--blood),#5f0f09);color:var(--marble);border-color:var(--ember)}
/* EFEK DARAH (digambar di canvas) */
#fx{position:fixed;inset:0;width:100%;height:100%;z-index:80;pointer-events:none}
/* LATAR BERGERAK + BAR ATAS */
#bg{position:fixed;inset:0;width:100%;height:100%;z-index:0;pointer-events:none}
main,footer{position:relative;z-index:1}
.hero::before{display:none}
.top{position:sticky;top:0;z-index:45;display:flex;align-items:center;gap:1rem;min-height:58px;padding:.7rem 1rem;background:rgba(18,10,8,.8);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);border-bottom:1px solid #3a2118}
.burger{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;width:44px;height:44px;border-radius:50%;background:rgba(155,28,19,.25);border:1px solid var(--gold);cursor:pointer;transition:background .2s,box-shadow .2s}
.burger:hover{background:rgba(224,86,31,.35);box-shadow:0 0 18px rgba(224,86,31,.5)}
.burger i{display:block;width:20px;height:3px;border-radius:3px;background:var(--gold);transition:transform .35s,opacity .25s}
.burger.open i:nth-child(1){transform:translateY(9px) rotate(45deg)}
.burger.open i:nth-child(2){opacity:0}
.burger.open i:nth-child(3){transform:translateY(-9px) rotate(-45deg)}
.ttl{font-family:'Cinzel',serif;color:var(--gold);letter-spacing:.2em;font-size:.9rem}
body.lock{overflow:hidden}
.drawer{position:fixed;inset:0;z-index:40;display:flex;flex-direction:column;justify-content:center;padding:5.5rem 1rem 2rem;visibility:hidden;
background:radial-gradient(ellipse at 50% 100%,rgba(155,28,19,.55),transparent 60%),#0c0605;
clip-path:circle(0px at 42px 30px);transition:clip-path .5s cubic-bezier(.7,0,.2,1),visibility 0s .5s}
.drawer.open{visibility:visible;clip-path:circle(150vmax at 42px 30px);transition:clip-path .55s cubic-bezier(.2,.7,.2,1),visibility 0s}
.drawer .menu{flex:0 1 auto;grid-auto-rows:74px}

body.pressing{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
/* TOMBOL SUARA */
.snd{margin-left:auto;width:42px;height:42px;border-radius:50%;background:rgba(155,28,19,.25);border:1px solid var(--gold);color:var(--gold);display:grid;place-items:center;cursor:pointer;transition:background .2s}
.snd:hover{background:rgba(224,86,31,.35)}
.snd .x{display:none}.snd.off .x{display:block}.snd.off .w{display:none}

/* MENU PENUH (beranda dan laci) */
.hero{padding:1rem 1rem 1.4rem}
.hero h1{font-size:clamp(1.9rem,7vw,3.2rem)}
.hero .tag{margin:.8rem auto 0}
.hero .head{padding-top:1.4rem}
.hero{min-height:calc(100vh - 58px);min-height:calc(100dvh - 58px)}
.menu{flex:1;display:grid;grid-auto-rows:minmax(64px,1fr);gap:.7rem;width:min(560px,100%);margin:1.2rem auto 0}
.menu a{position:relative;overflow:hidden;display:flex;align-items:center;gap:1rem;padding:0 1.2rem;text-align:left;text-decoration:none;color:var(--marble);
background:linear-gradient(90deg,rgba(155,28,19,.5),rgba(40,8,5,.6));border:1px solid #3a2118;border-left:4px solid var(--gold);transition:transform .2s,border-color .2s,box-shadow .2s,background .2s}
.menu a::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .25s;background:radial-gradient(260px circle at var(--mx,50%) var(--my,50%),rgba(224,86,31,.38),transparent 70%)}
.menu a:hover::before{opacity:1}
.menu a:hover,.menu a.on{transform:translateX(6px);border-left-color:var(--ember);box-shadow:0 0 24px rgba(224,86,31,.4)}
.menu a.on{background:linear-gradient(90deg,rgba(224,86,31,.5),rgba(40,8,5,.6))}
.menu .no{font-family:'Cinzel',serif;color:var(--gold);font-size:1.05rem;width:2.2rem;text-align:center}
.menu .mt{flex:1;display:grid;gap:.1rem}
.menu b{font-family:'Cinzel',serif;letter-spacing:.16em;font-size:clamp(.95rem,3.6vw,1.2rem)}
.menu small{color:var(--muted);font-size:1rem;line-height:1.2}
.menu .ar{color:var(--ember);font-size:1.9rem;line-height:1;transition:transform .2s}
.menu a:hover .ar{transform:translateX(6px)}
.hero.active .menu a,.drawer.open .menu a{animation:rise .5s ease-out both}
.menu a:nth-child(2){animation-delay:.07s!important}.menu a:nth-child(3){animation-delay:.14s!important}
.menu a:nth-child(4){animation-delay:.21s!important}.menu a:nth-child(5){animation-delay:.28s!important}.menu a:nth-child(6){animation-delay:.35s!important}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
/* KOMPATIBEL HP DAN KOMPUTER */
html{-webkit-text-size-adjust:100%;text-size-adjust:100%;overflow-x:hidden}
a,button{touch-action:manipulation}
.top{padding-top:calc(.7rem + env(safe-area-inset-top,0px));padding-left:max(1rem,env(safe-area-inset-left,0px));padding-right:max(1rem,env(safe-area-inset-right,0px))}
section,.hero,footer{padding-left:max(1.2rem,env(safe-area-inset-left,0px));padding-right:max(1.2rem,env(safe-area-inset-right,0px))}
.drawer{overflow-y:auto;justify-content:flex-start;padding-bottom:max(2rem,env(safe-area-inset-bottom,0px))}
.drawer .menu{margin:auto}
@media(min-width:900px){.hero{justify-content:center}.menu{flex:0 0 auto;grid-auto-rows:84px}.drawer .menu{grid-auto-rows:78px}.hero h1{font-size:clamp(2.6rem,5vw,4rem)}.menu b{font-size:1.25rem}}
@media(max-height:520px){.menu{grid-auto-rows:minmax(54px,1fr)}.drawer .menu{grid-auto-rows:54px}.hero{min-height:0}}
.cur-dot,.cur-ring{position:fixed;left:0;top:0;z-index:90;pointer-events:none;border-radius:50%;opacity:0;transition:opacity .2s}
.cur-dot{width:8px;height:8px;margin:-4px 0 0 -4px;background:var(--ember);box-shadow:0 0 12px var(--ember)}
.cur-ring{width:38px;height:38px;margin:-19px 0 0 -19px;border:2px solid var(--blood);background:rgba(155,28,19,.12);
transition:opacity .2s,width .25s,height .25s,margin .25s,background .25s,border-color .25s,box-shadow .25s}
.cur-ring.big{width:64px;height:64px;margin:-32px 0 0 -32px;border-color:var(--ember);background:rgba(155,28,19,.28)}
.cur-ring.press{width:46px;height:46px;margin:-23px 0 0 -23px;background:rgba(110,12,7,.9);border-color:#6a0f08;box-shadow:0 0 28px rgba(155,28,19,.9)}
.trail{position:fixed;z-index:70;width:7px;height:7px;margin:-3px 0 0 -3px;border-radius:50%;pointer-events:none;background:var(--blood);box-shadow:0 0 8px var(--blood)}
.has-cursor,.has-cursor a,.has-cursor button{cursor:none}
.has-cursor .cur-dot,.has-cursor .cur-ring{opacity:1}

@media(max-width:520px){.data{grid-template-columns:1fr;gap:.1rem}.data dd{margin-bottom:.8rem}.nav{justify-content:flex-start}.nav a{font-size:.75rem}}
@media(prefers-reduced-motion:reduce){.hero::before{animation:none}.bar i{transition:none}.page.active{animation:none}}
"""

JS = r"""
(function(){
var NAMES=['beranda','tentang','kemampuan','materi','kontak'];
var pages={},links=document.querySelectorAll('[data-go]'),portal=document.getElementById('portal');
NAMES.forEach(function(n){pages[n]=document.getElementById(n)});
var cur=null,busy=false;
var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

var drawer=document.getElementById('drawer'),burger=document.getElementById('burger'),ttl=document.getElementById('ttl');
function setDrawer(o){drawer.classList.toggle('open',o);burger.classList.toggle('open',o);burger.setAttribute('aria-expanded',o);document.body.classList.toggle('lock',o)}
burger.addEventListener('click',function(){playSfx('menu');setDrawer(!drawer.classList.contains('open'))});
var tagEl=document.querySelector('.tag'),tagTxt=tagEl.textContent,tt;
function typeMotto(){
  clearInterval(tt);
  if(reduce){tagEl.textContent=tagTxt;return}
  var i=0;tagEl.textContent='';tagEl.classList.add('typing');
  tt=setInterval(function(){i++;tagEl.textContent=tagTxt.slice(0,i);
    if(i>=tagTxt.length){clearInterval(tt);tagEl.classList.remove('typing')}},32);
}
function countUp(){
  document.querySelectorAll('.pc').forEach(function(el){
    var v=+el.dataset.v,t0=performance.now();
    (function step(now){var k=Math.min((now-t0)/1600,1);el.textContent=Math.round(v*(1-Math.pow(1-k,3)))+'%';if(k<1)requestAnimationFrame(step)})(t0);
  });
}
function show(n){
  NAMES.forEach(function(k){pages[k].classList.toggle('active',k===n)});
  document.querySelectorAll('.menu a').forEach(function(a){a.classList.toggle('on',a.dataset.go===n)});
  var lb=document.querySelector('.drawer a[data-go="'+n+'"] b');ttl.textContent=(n==='beranda'||!lb)?'':lb.textContent;
  cur=n;window.scrollTo(0,0);
  document.querySelectorAll('.bar i').forEach(function(b){b.style.width='0'});
  if(n==='kemampuan'){setTimeout(function(){
    document.querySelectorAll('.bar i').forEach(function(b){b.style.width=b.dataset.v+'%'});countUp()},350)}
  if(n==='beranda')typeMotto();
}

function go(n,x,y,push){
  if(busy||n===cur||!pages[n])return;
  if(push!==false){try{history.pushState(null,'','#'+n)}catch(err){}}
  if(reduce||!portal.animate){show(n);return}
  busy=true;setTimeout(function(){busy=false},1200);
  var big='150vmax',a='circle(0px at '+x+'px '+y+'px)',b='circle('+big+' at '+x+'px '+y+'px)';
  portal.style.background='radial-gradient(circle at '+x+'px '+y+'px,#ff8a3d 0,#e0561f 8%,#9b1c13 30%,#3a0806 65%,#120a08 100%)';
  portal.animate([{clipPath:a},{clipPath:b}],{duration:300,easing:'ease-in',fill:'forwards'}).onfinish=function(){
    show(n);
    portal.animate([{clipPath:b},{clipPath:a}],{duration:380,easing:'ease-out',fill:'forwards'}).onfinish=function(){busy=false};
  };
}

links.forEach(function(el){
  el.addEventListener('click',function(ev){
    ev.preventDefault();playSfx('menu');setDrawer(false);
    var r=el.getBoundingClientRect();
    var x=ev.clientX||r.left+r.width/2,y=ev.clientY||r.top+r.height/2;
    go(el.dataset.go,x,y);
  });
});
function fromHash(){var h=location.hash.replace('#','');return NAMES.indexOf(h)>-1?h:'beranda'}
window.addEventListener('popstate',function(){go(fromHash(),innerWidth/2,innerHeight/2,false)});
show(fromHash());

/* ---------- SUARA: pakai file kalau ada, kalau tidak pakai suara buatan ---------- */
var CFG=window.CFG||{sfx:{}},muted=false,AC=null,hum=null;
try{muted=localStorage.getItem('gowMute')==='1'}catch(err){}
var snd=document.getElementById('snd');snd.classList.toggle('off',muted);
function ac(){
  if(!AC){var C=window.AudioContext||window.webkitAudioContext;if(C)AC=new C()}
  if(AC&&AC.state==='suspended')AC.resume();return AC;
}
function noiseBuf(sec){var c=ac(),b=c.createBuffer(1,Math.floor(c.sampleRate*sec),c.sampleRate),d=b.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=Math.random()*2-1;return b}
function env(g,t,a,d,peak){g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(peak,t+a);g.gain.exponentialRampToValueAtTime(0.0001,t+a+d)}
function tone(c,out,type,f0,f1,t,dur,peak){
  var o=c.createOscillator(),g=c.createGain();o.type=type;o.frequency.setValueAtTime(f0,t);o.frequency.exponentialRampToValueAtTime(f1,t+dur);
  env(g,t,.005,dur,peak);o.connect(g);g.connect(out);o.start(t);o.stop(t+dur+.05);
}
function hiss(c,out,ftype,f0,f1,t,dur,peak){
  var n=c.createBufferSource(),f=c.createBiquadFilter(),g=c.createGain();n.buffer=noiseBuf(dur+.05);f.type=ftype;
  f.frequency.setValueAtTime(f0,t);f.frequency.exponentialRampToValueAtTime(f1,t+dur);env(g,t,.003,dur,peak);n.connect(f);f.connect(g);g.connect(out);n.start(t);
}
function synth(k,v){
  var c=ac();if(!c)return;var t=c.currentTime,m=c.createGain();m.gain.value=.9;m.connect(c.destination);
  if(k==='menu'){            /* dentang logam rendah + klik tajam */
    tone(c,m,'triangle',220,110,t,.4,.45);tone(c,m,'sine',660,640,t,.5,.12);hiss(c,m,'bandpass',2200,2200,t,.08,.3);
  }else{                     /* darah pecah: hantaman berat + cipratan basah */
    v=v==null?.5:v;
    tone(c,m,'sine',130,38,t,.35,.9*(.4+v));hiss(c,m,'lowpass',1600,180,t,.55,.8*(.5+v));
    for(var i=0;i<3+Math.round(v*5);i++)hiss(c,m,'bandpass',rnd(900,2600),rnd(300,900),t+.05+Math.random()*.35,.07,.25);
  }
}
var SFX={menu:{src:CFG.sfx.menu,ok:null},blood:{src:CFG.sfx.blood,ok:null}};
Object.keys(SFX).forEach(function(k){
  var o=SFX[k];if(!o.src){o.ok=false;return}
  var a=new Audio();a.preload='auto';a.src=o.src;o.a=a;
  a.addEventListener('canplaythrough',function(){o.ok=true});a.addEventListener('error',function(){o.ok=false});
});
function playSfx(k,v){
  if(muted)return;var o=SFX[k];
  if(!o||o.ok===false){synth(k,v);return}
  var a=o.ok?o.a.cloneNode(true):o.a;a.volume=Math.min(1,.55+(v==null?.3:v)*.45);a.currentTime=0;
  var pr=a.play();if(pr&&pr.catch)pr.catch(function(){o.ok=false;synth(k,v)});
}
/* dengung yang naik nadanya selama darah berkumpul */
function humStart(){
  if(muted||hum)return;var c=ac();if(!c)return;
  var o=c.createOscillator(),f=c.createBiquadFilter(),g=c.createGain();
  o.type='sawtooth';o.frequency.value=48;f.type='lowpass';f.frequency.value=160;g.gain.value=0.0001;
  o.connect(f);f.connect(g);g.connect(c.destination);o.start();g.gain.exponentialRampToValueAtTime(.06,c.currentTime+.4);
  hum={o:o,f:f,g:g};
}
function humSet(e){if(!hum)return;var t=AC.currentTime;hum.o.frequency.setTargetAtTime(48+e*80,t,.1);hum.f.frequency.setTargetAtTime(160+e*700,t,.1);hum.g.gain.setTargetAtTime(.05+e*.12,t,.1)}
function humStop(){if(!hum)return;var h=hum,t=AC.currentTime;hum=null;h.g.gain.cancelScheduledValues(t);h.g.gain.setTargetAtTime(.0001,t,.05);h.o.stop(t+.3)}
function stopHumIfIdle(){for(var k in presses)return;humStop();document.body.classList.remove('pressing')}

snd.addEventListener('click',function(){
  muted=!muted;snd.classList.toggle('off',muted);
  try{localStorage.setItem('gowMute',muted?'1':'0')}catch(err){}
  if(muted)humStop();else playSfx('menu');
});

/* ---------- EFEK DARAH: berkumpul saat ditahan, pecah saat dilepas ---------- */
var cv=document.getElementById('fx'),cx=cv.getContext('2d'),W=0,H=0;
function size(){var d=Math.min(window.devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0)}
size();addEventListener('resize',size);
var presses={},gath=[],fly=[],splats=[],stains=[],rings=[],fades=[],running=false,last=0,mainEl=document.querySelector('main');
function rnd(a,b){return a+Math.random()*(b-a)}
function ease(k){return 1-Math.pow(1-k,2)}
function lerp(a,b,t){return Math.round(a+(b-a)*t)}
function fill(k){return k*k*(3-2*k)}
function rad(p){return 12+fill(p.k)*58+p.pulse*5}
function loop(){if(!running){running=true;last=performance.now();requestAnimationFrame(frame)}}

document.addEventListener('pointerdown',function(ev){
  if(ev.button>0)return;
  if(ev.target.closest&&ev.target.closest('input'))return;
  document.body.classList.add('pressing');
  presses[ev.pointerId]={bx:ev.clientX,by:ev.clientY,st:0,ang:0,x:ev.clientX,y:ev.clientY,t0:performance.now(),t:0,k:0,acc:0,pulse:0,seed:Math.random()*10,ready:false,dead:false};
  humStart();loop();
});
document.addEventListener('pointermove',function(ev){var p=presses[ev.pointerId];if(p){p.x=ev.clientX;p.y=ev.clientY}});
function release(ev){var p=presses[ev.pointerId];if(!p)return;p.dead=true;delete presses[ev.pointerId];stopHumIfIdle();p.x=p.bx;p.y=p.by;burst(p)}
document.addEventListener('pointerup',release);
function fizzle(ev){
  var p=presses[ev.pointerId];if(!p)return;p.dead=true;delete presses[ev.pointerId];stopHumIfIdle();p.x=p.bx;p.y=p.by;
  fades.push({x:p.x,y:p.y,r:rad(p),age:0});
  for(var i=0;i<5;i++)fly.push({x:p.x,y:p.y,vx:rnd(-50,50),vy:rnd(-20,30),r:rnd(1.8,3.5),life:rnd(.4,.7),age:0});
  loop();
}
document.addEventListener('pointercancel',fizzle);
window.addEventListener('blur',function(){for(var id in presses)fizzle({pointerId:id})});

document.addEventListener('touchmove',function(ev){
  if(ev.target.closest&&ev.target.closest('input'))return;
  var held=false;for(var k in presses){if(performance.now()-presses[k].t0>250)held=true}
  if(held&&ev.cancelable)ev.preventDefault();
},{passive:false});
document.addEventListener('contextmenu',function(ev){for(var k in presses){ev.preventDefault();return}});

function burst(p){
  var e=fill(p.k),r=rad(p),n=Math.round(16+e*70),i;
  playSfx('blood',e);
  for(i=0;i<n;i++){
    var a=rnd(0,6.283),s=rnd(120,380)*(.55+e*.9);
    fly.push({x:p.x,y:p.y,vx:Math.cos(a)*s,vy:Math.sin(a)*s-60,r:rnd(1.8,5)+e*rnd(0,5),life:rnd(.45,1)+e*.35,age:0});
  }
  var sp=[];for(i=0;i<14;i++)sp.push(i%2?rnd(.55,.8):rnd(.95,1.4));
  splats.push({x:p.x,y:p.y,R:r*1.7+16,sp:sp,age:0,rot:rnd(0,6.283)});
  rings.push({x:p.x,y:p.y,r:r,e:e,age:0});
  if(navigator.vibrate)navigator.vibrate(e>.6?[25,15,45]:12);
  if(e>.45&&mainEl&&mainEl.animate)mainEl.animate([{transform:'translate(0,0)'},{transform:'translate(-5px,3px)'},{transform:'translate(4px,-3px)'},{transform:'translate(-2px,2px)'},{transform:'translate(0,0)'}],{duration:280});
  loop();
}

function frame(now){
  var dt=Math.min((now-last)/1000,.05),i,j,id,p,any=false;
  last=now;cx.clearRect(0,0,W,H);

  /* noda kecil yang tertinggal */
  for(i=stains.length-1;i>=0;i--){
    var s=stains[i];s.age+=dt;
    if(s.age>s.life){stains.splice(i,1);continue}
    cx.fillStyle='rgba(110,12,7,'+(.85*(1-s.age/s.life))+')';
    cx.beginPath();cx.arc(s.x,s.y,s.r,0,6.283);cx.fill();
  }

  /* cipratan besar saat pecah */
  for(i=splats.length-1;i>=0;i--){
    var q=splats[i];q.age+=dt;
    if(q.age>2.6){splats.splice(i,1);continue}
    var sc=.35+.65*ease(Math.min(q.age/.16,1)),al=q.age<.7?1:1-(q.age-.7)/1.9,m=q.sp.length;
    cx.save();cx.translate(q.x,q.y);cx.rotate(q.rot);cx.beginPath();
    for(j=0;j<m;j++){
      var an=j/m*6.283,rr=q.R*sc*q.sp[j],x=Math.cos(an)*rr,y=Math.sin(an)*rr;
      j?cx.lineTo(x,y):cx.moveTo(x,y);
    }
    cx.closePath();
    var g=cx.createRadialGradient(0,0,0,0,0,q.R*sc*1.2);
    g.addColorStop(0,'rgba(60,4,2,'+al+')');g.addColorStop(.6,'rgba(122,15,8,'+al+')');g.addColorStop(1,'rgba(155,28,19,'+al+')');
    cx.fillStyle=g;cx.strokeStyle='rgba(122,15,8,'+al+')';cx.lineJoin='round';cx.lineWidth=7;
    cx.stroke();cx.fill();cx.restore();
  }

  /* gelombang kejut */
  for(i=rings.length-1;i>=0;i--){
    var rg=rings[i];rg.age+=dt;
    if(rg.age>.5){rings.splice(i,1);continue}
    cx.strokeStyle='rgba(224,86,31,'+(1-rg.age/.5)+')';cx.lineWidth=3;
    cx.beginPath();cx.arc(rg.x,rg.y,rg.r+rg.age*(300+rg.e*300),0,6.283);cx.stroke();
  }

  /* percikan yang terbang */
  cx.lineCap='round';
  for(i=fly.length-1;i>=0;i--){
    var f=fly[i];f.age+=dt;
    if(f.age>f.life){
      if(f.r>3||Math.random()<.35)stains.push({x:f.x,y:f.y,r:f.r*1.3,age:0,life:rnd(1.6,2.6)});
      fly.splice(i,1);continue;
    }
    f.vy+=900*dt;f.vx*=.992;f.x+=f.vx*dt;f.y+=f.vy*dt;
    cx.strokeStyle='#8a120a';cx.lineWidth=f.r*2;
    cx.beginPath();cx.moveTo(f.x-f.vx*.025,f.y-f.vy*.025);cx.lineTo(f.x,f.y);cx.stroke();
  }

  /* tetes darah yang tertarik ke titik sentuh */
  for(i=gath.length-1;i>=0;i--){
    var d=gath[i];
    if(d.p.dead){gath.splice(i,1);continue}
    var dx=d.p.bx-d.x,dy=d.p.by-d.y,dist=Math.sqrt(dx*dx+dy*dy)||1;
    if(dist<rad(d.p)*.7){d.p.pulse=Math.min(d.p.pulse+.6,1.5);gath.splice(i,1);continue}
    var ux=dx/dist,uy=dy/dist;
    d.vx+=(ux*700-uy*d.sw*260)*dt;d.vy+=(uy*700+ux*d.sw*260)*dt;
    d.vx*=.985;d.vy*=.985;d.x+=d.vx*dt;d.y+=d.vy*dt;
    cx.strokeStyle='rgba(140,18,10,.65)';cx.lineWidth=d.r*1.6;
    cx.beginPath();cx.moveTo(d.x-d.vx*.045,d.y-d.vy*.045);cx.lineTo(d.x,d.y);cx.stroke();
    cx.fillStyle='#a3190f';cx.beginPath();cx.arc(d.x,d.y,d.r,0,6.283);cx.fill();
    cx.fillStyle='rgba(255,200,180,.35)';cx.beginPath();cx.arc(d.x-d.r*.3,d.y-d.r*.3,d.r*.35,0,6.283);cx.fill();
  }

  for(i=fades.length-1;i>=0;i--){
    var fd=fades[i];fd.age+=dt;
    if(fd.age>.5){fades.splice(i,1);continue}
    var fk=1-fd.age/.5;cx.fillStyle='rgba(110,12,7,'+(.9*fk)+')';
    cx.beginPath();cx.arc(fd.x,fd.y,fd.r*fk,0,6.283);cx.fill();
  }

  /* gumpalan darah di titik sentuh: makin lama makin besar, pekat, dan bergetar */
  for(id in presses){
    p=presses[id];any=true;
    var tx=p.x-p.bx,ty=p.y-p.by,sm=Math.min(1,dt*16);
    p.bx+=tx*sm;p.by+=ty*sm;
    var spd=Math.sqrt(tx*tx+ty*ty)*sm/Math.max(dt,.001);
    if(spd>20)p.ang=Math.atan2(ty,tx);
    p.st+=(Math.min(spd/1200,.4)-p.st)*Math.min(1,dt*10);
    if(spd>350&&Math.random()<dt*25)stains.push({x:p.bx,y:p.by,r:rnd(1.5,4.5),age:0,life:rnd(1.2,2)});
    p.t=(now-p.t0)/1000;p.k=Math.min(p.t/5,1);p.pulse*=Math.pow(.02,dt);
    var e=fill(p.k),R0=rad(p);humSet(e);
    if(p.k>=1&&!p.ready){p.ready=true;if(navigator.vibrate)navigator.vibrate(20)}
    p.acc+=(5+e*50)*dt;
    while(p.acc>=1){
      p.acc--;var a=rnd(0,6.283),dd=rnd(90,200)+e*50;
      gath.push({x:p.bx+Math.cos(a)*dd,y:p.by+Math.sin(a)*dd,vx:0,vy:0,r:rnd(2.2,6),p:p,sw:Math.random()<.5?1:-1});
    }
    for(j=0;j<2;j++){   /* cincin yang menyempit = darah sedang berkumpul */
      var ph=(p.t*1.1+j*.5)%1;
      cx.strokeStyle='rgba(224,86,31,'+(.35*ph*(.4+e*.6))+')';cx.lineWidth=1.5;
      cx.beginPath();cx.arc(p.bx,p.by,R0*(3.2-ph*2.2),0,6.283);cx.stroke();
    }
    var jit=p.ready?.12:.06,sp1=p.ready?18:6,sp2=p.ready?24:9,pts=36;
    cx.save();cx.shadowColor='rgba(155,28,19,.9)';cx.shadowBlur=18+e*24;cx.beginPath();
    for(j=0;j<=pts;j++){
      var an=j/pts*6.283,rr=R0*(1+jit*Math.sin(an*3+p.t*sp1+p.seed)+jit*.7*Math.sin(an*5-p.t*sp2))*(1+p.st*Math.cos(2*(an-p.ang)));
      var bx=p.bx+Math.cos(an)*rr,by=p.by+Math.sin(an)*rr;
      j?cx.lineTo(bx,by):cx.moveTo(bx,by);
    }
    cx.closePath();
    var gr=cx.createRadialGradient(p.bx-R0*.25,p.by-R0*.3,R0*.1,p.bx,p.by,R0*1.1);
    gr.addColorStop(0,'rgb('+lerp(196,110,e)+','+lerp(33,10,e)+','+lerp(15,6,e)+')');
    gr.addColorStop(1,'rgb('+lerp(155,60,e)+','+lerp(28,4,e)+','+lerp(19,2,e)+')');
    cx.fillStyle=gr;cx.fill();cx.shadowBlur=0;
    cx.fillStyle='rgba(255,200,180,.22)';cx.beginPath();
    cx.ellipse(p.bx-R0*.35,p.by-R0*.4,R0*.22,R0*.12,-.6,0,6.283);cx.fill();cx.restore();
  }

  if(any||fades.length||gath.length||fly.length||splats.length||stains.length||rings.length)requestAnimationFrame(frame);
  else{running=false;cx.clearRect(0,0,W,H)}
}

/* ---------- LATAR BERGERAK: bara api, abu, kabut, cahaya lava ---------- */
var bg=document.getElementById('bg'),bx=bg.getContext('2d'),bw=0,bh=0,bp=[],bt=0,ptr={x:-999,y:-999,on:false};
function spawnP(init){return{x:rnd(0,bw),y:init?rnd(0,bh):bh+rnd(10,60),r:rnd(1,3.4),vy:rnd(14,46),ph:rnd(0,6.283),sw:rnd(.4,1.4),ash:Math.random()<.3,vx:0,ey:0}}
function bsize(){
  var d=Math.min(window.devicePixelRatio||1,1.5);bw=innerWidth;bh=innerHeight;bg.width=bw*d;bg.height=bh*d;bx.setTransform(d,0,0,d,0,0);
  var n=Math.round(Math.max(40,Math.min(90,bw*bh/12000)));while(bp.length<n)bp.push(spawnP(true));bp.length=n;
}
bsize();addEventListener('resize',bsize);
document.addEventListener('pointermove',function(ev){ptr.x=ev.clientX;ptr.y=ev.clientY;ptr.on=true});
document.addEventListener('pointerdown',function(ev){ptr.x=ev.clientX;ptr.y=ev.clientY;ptr.on=true});
function ptrOff(ev){if(ev.pointerType!=='mouse')ptr.on=false}
document.addEventListener('pointerup',ptrOff);document.addEventListener('pointercancel',ptrOff);
document.documentElement.addEventListener('mouseleave',function(){ptr.on=false});
function bgframe(now){
  var dt=Math.min((now-(bgframe.l||now))/1000,.05),i,p,k,pr=null;bgframe.l=now;bt+=dt;
  for(k in presses){pr=presses[k];break}
  bx.clearRect(0,0,bw,bh);
  for(i=0;i<3;i++){   /* kabut yang melayang */
    var sx=((bt*(8+i*5)+i*bw*.4)%(bw+500))-250,sy=bh*(.25+.28*i)+Math.sin(bt*.25+i*2)*50;
    var sg=bx.createRadialGradient(sx,sy,0,sx,sy,280);sg.addColorStop(0,'rgba(120,30,18,.10)');sg.addColorStop(1,'rgba(120,30,18,0)');
    bx.fillStyle=sg;bx.fillRect(sx-280,sy-280,560,560);
  }
  var pulse=.55+.25*Math.sin(bt*1.3)+.1*Math.sin(bt*3.1);   /* cahaya lava berdenyut di bawah */
  var lg=bx.createRadialGradient(bw/2+Math.sin(bt*.4)*bw*.2,bh*1.05,0,bw/2,bh*1.05,bh*.9);
  lg.addColorStop(0,'rgba(224,86,31,'+(.28*pulse)+')');lg.addColorStop(.5,'rgba(155,28,19,'+(.14*pulse)+')');lg.addColorStop(1,'rgba(155,28,19,0)');
  bx.fillStyle=lg;bx.fillRect(0,0,bw,bh);
  if(ptr.on){   /* sorot api di bawah kursor atau jari */
    var g2=bx.createRadialGradient(ptr.x,ptr.y,0,ptr.x,ptr.y,190);g2.addColorStop(0,'rgba(224,86,31,'+(pr?.3:.16)+')');g2.addColorStop(1,'rgba(224,86,31,0)');
    bx.fillStyle=g2;bx.fillRect(ptr.x-190,ptr.y-190,380,380);
  }
  for(i=0;i<bp.length;i++){
    p=bp[i];
    if(ptr.on){
      var dx=p.x-ptr.x,dy=p.y-ptr.y,d=Math.sqrt(dx*dx+dy*dy)||1;
      if(pr){if(d<280){var f=(1-d/280)*900*dt;p.vx-=dx/d*f;p.ey-=dy/d*f}}      /* ditahan: bara tersedot ke titik sentuh */
      else if(d<140){var f2=(1-d/140)*700*dt;p.vx+=dx/d*f2;p.ey+=dy/d*f2}      /* digerakkan: bara tertiup menjauh */
    }
    p.y+=(-p.vy+p.ey)*dt;p.x+=(Math.sin(bt*p.sw+p.ph)*18+p.vx)*dt;
    p.vx*=Math.pow(.2,dt);p.ey*=Math.pow(.2,dt);
    if(p.y<-20||p.x<-30||p.x>bw+30||p.y>bh+80){bp[i]=spawnP(false);continue}
    var near=ptr.on?Math.max(0,1-Math.sqrt(Math.pow(p.x-ptr.x,2)+Math.pow(p.y-ptr.y,2))/160):0;
    var al=Math.max(0,Math.min(1,p.y/(bh*.3)))*(.6+.4*Math.sin(bt*5+p.ph*3));
    if(p.ash){bx.fillStyle='rgba(200,185,165,'+(.16*al+near*.2)+')';bx.beginPath();bx.arc(p.x,p.y,p.r*.8,0,6.283);bx.fill()}
    else{
      bx.fillStyle='rgba(224,86,31,'+(.18*al+near*.2)+')';bx.beginPath();bx.arc(p.x,p.y,p.r*3,0,6.283);bx.fill();
      bx.fillStyle='rgba(255,170,90,'+(.85*al+near*.15)+')';bx.beginPath();bx.arc(p.x,p.y,p.r,0,6.283);bx.fill();
    }
  }
  if(!reduce)requestAnimationFrame(bgframe);
}
requestAnimationFrame(bgframe);

/* ---------- Filter materi + tombol panah ---------- */
document.querySelectorAll('.filters button').forEach(function(bt){
  bt.addEventListener('click',function(){
    document.querySelectorAll('.filters button').forEach(function(x){x.classList.toggle('on',x===bt)});
    document.querySelectorAll('.part').forEach(function(pt){
      var ok=bt.dataset.f==='*'||pt.dataset.p===bt.dataset.f;pt.style.display=ok?'':'none';
      if(ok&&pt.animate)pt.animate([{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'none'}],{duration:300,easing:'ease-out'});
    });
  });
});
document.querySelectorAll('.mh').forEach(function(h){
  h.addEventListener('click',function(){
    var it=h.parentNode,o=!it.classList.contains('open');
    it.classList.toggle('open',o);h.setAttribute('aria-expanded',o);playSfx('menu');
  });
});
var rd={};try{rd=JSON.parse(localStorage.getItem('gowRead')||'{}')}catch(err){}
function paintRead(){
  var items=document.querySelectorAll('.mi'),n=0;
  items.forEach(function(it){
    var d=!!rd[it.dataset.id];it.classList.toggle('done',d);if(d)n++;
    it.querySelector('.read').textContent=d?'SUDAH DIBACA (BATALKAN)':'TANDAI SUDAH DIBACA';
  });
  document.getElementById('pct').textContent=n+' / '+items.length;
  document.getElementById('pbar').style.width=(items.length?n/items.length*100:0)+'%';
}
document.querySelectorAll('.read').forEach(function(bt){
  bt.addEventListener('click',function(){
    var id=bt.closest('.mi').dataset.id;if(rd[id])delete rd[id];else rd[id]=1;
    try{localStorage.setItem('gowRead',JSON.stringify(rd))}catch(err){}
    paintRead();
  });
});
paintRead();
document.addEventListener('keydown',function(ev){
  if(ev.key==='Escape'){setDrawer(false);return}
  if(ev.key!=='ArrowRight'&&ev.key!=='ArrowLeft')return;
  var i=NAMES.indexOf(cur)+(ev.key==='ArrowRight'?1:-1);
  if(i>=0&&i<NAMES.length)go(NAMES[i],innerWidth/2,innerHeight/2);
});

/* ---------- KURSOR DARAH (khusus PC) ---------- */
if(window.matchMedia('(hover:hover) and (pointer:fine)').matches){
  var cursorOn=false;
  var ring=document.createElement('div'),dot=document.createElement('div');
  ring.className='cur-ring';dot.className='cur-dot';document.body.appendChild(ring);document.body.appendChild(dot);
  var mx=innerWidth/2,my=innerHeight/2,rx=mx,ry=my,lastT=0;
  document.addEventListener('mousemove',function(ev){
    if(!cursorOn){cursorOn=true;document.body.classList.add('has-cursor')}
    mx=ev.clientX;my=ev.clientY;dot.style.transform='translate('+mx+'px,'+my+'px)';
    var now=performance.now();
    if(now-lastT>45&&!reduce){lastT=now;
      var t=document.createElement('div');t.className='trail';t.style.left=mx+'px';t.style.top=my+'px';document.body.appendChild(t);
      t.animate([{opacity:.8,transform:'scale(1)'},{opacity:0,transform:'translateY(22px) scale(.3)'}],{duration:650,easing:'ease-in'}).onfinish=function(){t.remove()};
    }
    var hot=ev.target.closest&&ev.target.closest('a,button,.card,.chips span,.edu li');
    ring.classList.toggle('big',!!hot);
  });
  document.addEventListener('mousedown',function(){ring.classList.add('press')});
  document.addEventListener('mouseup',function(){ring.classList.remove('press')});
  (function loop(){rx+=(mx-rx)*.18;ry+=(my-ry)*.18;ring.style.transform='translate('+rx+'px,'+ry+'px)';requestAnimationFrame(loop)})();
}

/* ---------- Kartu materi: cahaya mengikuti kursor, foto sedikit miring ---------- */
document.querySelectorAll('.card,.menu a').forEach(function(c){
  c.addEventListener('pointermove',function(ev){
    var r=c.getBoundingClientRect();c.style.setProperty('--mx',ev.clientX-r.left+'px');c.style.setProperty('--my',ev.clientY-r.top+'px')});
});
var fr=document.querySelector('.frame');
if(fr&&!reduce){
  document.getElementById('tentang').addEventListener('pointermove',function(ev){
    var x=(ev.clientX/innerWidth-.5)*14,y=(ev.clientY/innerHeight-.5)*-14;
    fr.style.transform='perspective(700px) rotateY('+x+'deg) rotateX('+y+'deg)'});
}
})();
"""


def e(teks):
    """Amankan teks supaya aman dimasukkan ke HTML."""
    return html.escape(str(teks))


def blok_html(b):
    jenis, isi = b[0], b[1]
    if jenis == "h":
        return f"<h4>{e(isi)}</h4>"
    if jenis == "p":
        return f"<p>{e(isi)}</p>"
    if jenis == "sub":
        return f'<p class="sb">{e(isi)}</p>'
    if jenis == "ul":
        return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in isi) + "</ul>"
    if jenis == "kv":
        return '<dl class="kv">' + "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in isi) + "</dl>"
    if jenis == "steps":
        return '<ol class="steps">' + "".join(f"<li><b>{e(k)}</b><span>{e(v)}</span></li>" for k, v in isi) + "</ol>"
    return ""


def seksi_materi():
    hasil = []
    for pi, (nama, daftar) in enumerate(MATERI, 1):
        items = ""
        for mi, (no, judul, (peran, pemateri), blok) in enumerate(daftar, 1):
            isi = "".join(blok_html(b) for b in blok)
            items += (
                f'<article class="mi" data-id="p{pi}m{mi}">'
                f'<button class="mh" aria-expanded="false"><span class="mn">{e(no.upper())}</span>'
                f'<span class="mj">{e(judul)}<small class="pm">{e(peran)}: {e(pemateri)}</small></span><span class="ck" aria-hidden="true">&#10003;</span>'
                f'<span class="chev" aria-hidden="true"></span></button>'
                f'<div class="mb"><div class="mbi"><div class="mbc">{isi}'
                f'<button class="read">TANDAI SUDAH DIBACA</button></div></div></div></article>'
            )
        hasil.append(
            f'<div class="part" data-p="{e(nama)}"><h3 class="pth">{e(nama.upper())}'
            f'<small>{len(daftar)} materi</small></h3>{items}</div>'
        )
    return "".join(hasil)


def buat_html():
    data_diri = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in DATA_DIRI.items())

    skill = "".join(
        f'<div class="skill"><div class="row"><span>{e(n)}</span><span class="pc" data-v="{int(p)}">{int(p)}%</span></div>'
        f'<div class="bar"><i data-v="{int(p)}"></i></div><small>{e(ket)}</small></div>'
        for n, p, ket in SKILL
    )

    tools = "".join(f"<span>{e(t)}</span>" for t in TOOLS)
    edu = "".join(
        f'<li><div class="eh"><span class="jj">{e(j)}</span><span class="th">{e(t)}</span></div>'
        f'<b>{e(n)}</b><span class="k">{e(k)}</span></li>'
        for j, n, k, t in PENDIDIKAN
    )
    romawi = ["I", "II", "III", "IV", "V", "VI"]

    def item(i, key, judul, ket):
        return (
            f'<a href="#{key}" data-go="{key}"><span class="no">{romawi[i]}</span>'
            f'<span class="mt"><b>{e(judul)}</b><small>{e(ket)}</small></span>'
            f'<span class="ar">&rsaquo;</span></a>'
        )

    menu_all = "".join(item(i, *m) for i, m in enumerate(MENU))
    menu_home = "".join(item(i, *m) for i, m in enumerate(m for m in MENU if m[0] != "beranda"))
    cfg = json.dumps(
        {"sfx": {"menu": SUARA_MENU, "blood": SUARA_DARAH}},
        ensure_ascii=False,
    ).replace("</", "<\\/")
    seksi = seksi_materi()
    total = sum(len(d) for _, d in MATERI)
    filters = '<button class="on" data-f="*">SEMUA</button>' + "".join(
        f'<button data-f="{e(n)}">{e(n.upper())}</button>' for n, _ in MATERI
    )

    kontak = "".join(
        f'<a href="{e(link)}" target="_blank" rel="noopener"><b>{e(label)}</b>{e(teks)}</a>'
        for label, teks, link in KONTAK
    )

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#120a08">
<title>Biodata {e(NAMA)}</title>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;900&family=Cormorant+Garamond:wght@500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<canvas id="bg"></canvas>
<div id="portal"></div>
<canvas id="fx"></canvas>
<div class="top"><button class="burger" id="burger" aria-label="Buka menu" aria-expanded="false"><i></i><i></i><i></i></button><span class="ttl" id="ttl"></span><button class="snd" id="snd" aria-label="Suara hidup atau mati"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9H4z"/><path class="w" d="M16.5 8.5a5 5 0 010 7"/><path class="w" d="M19 6a8.5 8.5 0 010 12"/><path class="x" d="M17 9l5 6M22 9l-5 6"/></svg></button></div>
<div class="drawer" id="drawer"><nav class="menu">{menu_all}</nav></div>

<main>
<header class="page hero" id="beranda"><div class="head">
  <h1>{e(NAMA)}</h1>
  <div class="sub">{e(STATUS)}</div>
  <p class="tag">{e(MOTTO)}</p>
  </div>
  <nav class="menu">{menu_home}</nav>
</header>

<section class="page" id="tentang"><h2>TENTANG SAYA</h2><div class="rule"></div>
  <div class="frame">
    <img src="{e(FOTO)}" alt="Foto {e(NAMA)}" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'">
    <div class="ph">Taruh {e(FOTO)}<br>di folder yang sama<br>dengan file ini</div>
  </div>
  <dl class="data">{data_diri}</dl>
  <p class="about">{e(TENTANG)}</p>
</section>

<section class="page" id="kemampuan"><h2>KEMAMPUAN</h2><div class="rule"></div>
  <div class="skills">{skill}</div>
  <div class="chips">{tools}</div>
  <h2 class="edu-h">PENDIDIKAN</h2><div class="rule"></div>
  <ol class="edu">{edu}</ol>
</section>

<section class="page" id="materi"><h2>MATERI PARTISI</h2><div class="rule"></div>
  <div class="prog"><div class="pl"><span>PROGRES BELAJAR</span><span id="pct">0 / {total}</span></div><div class="pb"><i id="pbar"></i></div></div>
  <div class="filters">{filters}</div>
  {seksi}
</section>

<section class="page" id="kontak"><h2>HUBUNGI SAYA</h2><div class="rule"></div>
  <div class="contact">{kontak}</div>
</section>
</main>

<footer><div class="key"></div>&copy; {TAHUN} {e(NAMA)}. Dibuat dengan semangat Sparta.</footer>
<script>window.CFG={cfg};</script>
<script>{JS}</script>
</body>
</html>"""


def main():
    folder = Path(__file__).resolve().parent
    hasil = folder / "index.html"
    hasil.write_text(buat_html(), encoding="utf-8")
    print(f"Berhasil! Website dibuat: {hasil}")

    if not (folder / FOTO).exists():
        print(f"Catatan: file '{FOTO}' belum ada di folder ini, taruh fotomu di sana ya.")

    webbrowser.open(hasil.as_uri())


if __name__ == "__main__":
    main()                                                                                                                                

