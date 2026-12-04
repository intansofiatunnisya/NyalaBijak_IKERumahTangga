
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
)
from io import BytesIO
from uuid import uuid4

st.set_page_config(
    page_title="NyalaBijak Simulasi IKE Rumah Tangga",
    page_icon="logo_NyalaBijak.png",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# STYLE
# =========================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(180deg, #F4F7F1 0%, #EDF3E9 45%, #E5EDE0 100%);
        color: #14251A;
    }

    .main .block-container {
        max-width: 1240px;
        padding-top: 1.2rem;
        padding-bottom: 3rem;
    }

    .hero {
        background: linear-gradient(135deg, #12351F 0%, #1F4A2D 48%, #476B3C 100%);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 30px;
        padding: 36px;
        box-shadow: 0 18px 38px rgba(18, 53, 31, 0.22);
        margin-bottom: 18px;
    }

    .hero-title {
        font-size: 36px;
        font-weight: 900;
        line-height: 1.14;
        color: #FFFDF6;
        margin-bottom: 12px;
        letter-spacing: -0.5px;
    }

    .hero-subtitle {
        font-size: 16.5px;
        line-height: 1.7;
        color: #EAF2E5;
        max-width: 930px;
    }

    .badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.14);
        color: #F7FFF2;
        padding: 8px 13px;
        border-radius: 999px;
        font-weight: 800;
        font-size: 13px;
        margin-right: 7px;
        margin-top: 15px;
        border: 1px solid rgba(255, 255, 255, 0.18);
    }

    /* Bagian ini sengaja dibuat tanpa kotak putih besar agar tidak muncul shape kosong */
    .section {
        background: transparent;
        border-radius: 0;
        padding: 0;
        border: none;
        box-shadow: none;
        margin-bottom: 20px;
    }

    .section-title {
        font-size: 24px;
        font-weight: 900;
        color: #12351F;
        margin-bottom: 5px;
        letter-spacing: -0.25px;
    }

    .section-caption {
        color: #536453;
        font-size: 14.5px;
        line-height: 1.55;
        margin-bottom: 18px;
    }

    .info-box {
        background: #EEF7EF;
        border: 1px solid #BED8C3;
        border-radius: 16px;
        padding: 14px 16px;
        color: #24442E;
        font-size: 14px;
        line-height: 1.55;
        margin-top: 12px;
    }

    .note-box {
        background: #F8F4E8;
        border: 1px solid #DED1A8;
        border-radius: 16px;
        padding: 14px 16px;
        color: #5D4A1E;
        font-size: 14px;
        line-height: 1.55;
        margin-top: 12px;
    }

    .soft-box {
        background: #FFFFFF;
        border: 1px solid #D7E3D6;
        border-radius: 18px;
        padding: 16px 18px;
        color: #2F4033;
        font-size: 14px;
        line-height: 1.6;
        margin-top: 12px;
        box-shadow: 0 8px 20px rgba(18, 53, 31, 0.06);
    }

    .metric-card {
        background: #FFFFFF;
        border: 1px solid #D7E3D6;
        border-radius: 22px;
        padding: 20px 16px;
        text-align: center;
        min-height: 132px;
        box-shadow: 0 8px 22px rgba(18, 53, 31, 0.08);
    }

    .metric-label {
        font-size: 13px;
        color: #5B6A5D;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .metric-value {
        color: #163D25;
        font-size: 27px;
        font-weight: 950;
        line-height: 1.1;
    }

    .metric-note {
        color: #758073;
        font-size: 12px;
        margin-top: 7px;
    }

    .green-box {
        background: #E7F4EA;
        border: 1px solid #B7D9BC;
        color: #1F5C2E;
        padding: 16px 18px;
        border-radius: 16px;
        line-height: 1.6;
        font-weight: 700;
    }

    .red-box {
        background: #FCECEC;
        border: 1px solid #F1B8B8;
        color: #8B2626;
        padding: 16px 18px;
        border-radius: 16px;
        line-height: 1.6;
        font-weight: 700;
    }

    .stButton > button {
        border-radius: 14px;
        background: #173D24;
        color: white;
        font-weight: 850;
        border: none;
        padding: 0.62rem 1rem;
        box-shadow: 0 8px 18px rgba(18, 53, 31, 0.16);
    }

    .stButton > button:hover {
        background: #285B35;
        color: white;
        border: none;
    }

    .stDownloadButton > button {
        border-radius: 14px;
        font-weight: 850;
        background: #173D24;
        color: white;
        border: none;
    }

    /* Samakan tampilan number_input estimasi dengan mode custom */
    div[data-testid="stNumberInput"]:has(input:disabled) {
        opacity: 1 !important;
    }

    div[data-testid="stNumberInput"]:has(input:disabled) > div,
    div[data-testid="stNumberInput"]:has(input:disabled) [data-baseweb="input"],
    div[data-testid="stNumberInput"]:has(input:disabled) [data-baseweb="base-input"] {
        opacity: 1 !important;
        background-color: #F1F3F6 !important;
    }

    div[data-testid="stNumberInput"] input:disabled,
    div[data-testid="stNumberInput"] input[disabled],
    div[data-testid="stNumberInput"] input[aria-disabled="true"] {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        caret-color: transparent !important;
        opacity: 1 !important;
        font-weight: 400 !important;
        background-color: #F1F3F6 !important;
        cursor: default !important;
    }

    /* Label input estimasi tetap hitam dan tidak pudar */
    div[data-testid="stNumberInput"]:has(input:disabled) label,
    div[data-testid="stNumberInput"]:has(input:disabled) label p,
    div[data-testid="stNumberInput"]:has(input:disabled) [data-testid="stWidgetLabel"],
    div[data-testid="stNumberInput"]:has(input:disabled) [data-testid="stWidgetLabel"] p {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        opacity: 1 !important;
        font-weight: 400 !important;
    }

    /* Hilangkan tombol minus dan plus hanya pada input watt estimasi */
    div[data-testid="stNumberInput"]:has(input:disabled) button {
        display: none !important;
    }

</style>
""", unsafe_allow_html=True)

# =========================================================
# LOAD DATA
# =========================================================
@st.cache_data
def load_data():
    base = Path(__file__).parent
    alat = pd.read_csv(base / "data_alat.csv")
    tarif = pd.read_csv(base / "tarif_pln.csv")
    return alat, tarif

df_alat, df_tarif = load_data()

# =========================================================
# SESSION STATE
# =========================================================
if "alat_terpilih" not in st.session_state:
    st.session_state.alat_terpilih = []

# Kondisi awal hanya disimpan ketika hasil simulasi sudah masuk kategori tidak hemat.
if "kondisi_awal" not in st.session_state:
    st.session_state.kondisi_awal = None

if "hasil_perbandingan" not in st.session_state:
    st.session_state.hasil_perbandingan = None

# =========================================================
# HELPER
# =========================================================
def rupiah(value):
    return f"Rp {value:,.0f}".replace(",", ".")

def safe_float(x, default=0.0):
    try:
        if pd.isna(x):
            return default
        return float(x)
    except Exception:
        return default

def pilih_watt(row, mode, watt_custom):
    if mode == "Estimasi daya rendah / watt minimum":
        return safe_float(row["Watt Min"], safe_float(row["Watt Umum"], 0))
    if mode == "Estimasi daya tinggi / watt maksimum":
        return safe_float(row["Watt Maks"], safe_float(row["Watt Umum"], 0))
    if mode == "Custom sesuai label alat":
        return safe_float(watt_custom, safe_float(row["Watt Umum"], 0))
    return safe_float(row["Watt Umum"], 0)

def normalisasi_jam_per_unit(jam, jumlah):
    """Selalu hasilkan satu durasi (0-24 jam) untuk setiap unit alat.

    Mendukung data lama berupa satu angka rata-rata dan data baru berupa list.
    Unit tambahan mengikuti jam unit terakhir sampai pengguna mengubahnya.
    """
    jumlah = max(1, int(jumlah))
    sumber = list(jam) if isinstance(jam, (list, tuple)) else [jam]
    if not sumber:
        sumber = [0.0]
    sumber = [min(24.0, max(0.0, safe_float(v, 0.0))) for v in sumber]
    return [sumber[i] if i < len(sumber) else sumber[-1] for i in range(jumlah)]


def hitung_kwh(watt, faktor_aktif, jumlah, jam, hari):
    """Jumlahkan jam tiap unit; unit yang berbeda boleh memiliki durasi berbeda."""
    jam_per_unit = normalisasi_jam_per_unit(jam, jumlah)
    return (float(watt) * float(faktor_aktif) * sum(jam_per_unit) * float(hari)) / 1000



def identifikasi_kelompok_prioritas_ike(df, luas_rumah, batas_ike=10.0):
    """Pilih kelompok alat prioritas dari kontribusi kWh bulanan, bukan urutan input.

    Jika IKE keseluruhan masih hemat, tidak ada kelompok merah.
    Jika IKE sudah tidak hemat, urutkan kelompok berdasarkan konsumsi
    paling tinggi dan tandai kelompok-kelompok utama sampai jumlah
    konsumsinya mencapai ambang 10 x luas rumah (dalam kWh/bulan).

    Warna ini hanya bantuan edukatif untuk mengidentifikasi prioritas
    evaluasi penggunaan energi; bukan klasifikasi resmi hemat/tidak hemat
    untuk alat secara individual.

    Nilai diambil dari kolom konsumsi yang sama dengan perhitungan IKE
    total agar hasil grafik konsisten dengan ringkasan simulasi.
    """
    if df.empty or safe_float(luas_rumah, 0) <= 0:
        return set()

    daftar = [
        (nomor, max(0.0, safe_float(row["Konsumsi (kWh/Bulan)"], 0.0)))
        for nomor, (_, row) in enumerate(df.iterrows(), start=1)
    ]
    ambang_kwh = float(batas_ike) * float(luas_rumah)
    total_kwh = sum(nilai for _, nilai in daftar)
    if total_kwh < ambang_kwh:
        return set()

    # Terbesar lebih dulu. Nomor alat hanya pemecah seri saat nilai sama,
    # bukan penentu warna berdasarkan waktu alat ditambahkan.
    daftar.sort(key=lambda entry: (-entry[1], entry[0]))
    prioritas = set()
    konsumsi_terpilih = 0.0
    for nomor, nilai in daftar:
        if konsumsi_terpilih >= ambang_kwh:
            break
        if nilai <= 0:
            continue
        prioritas.add(nomor)
        konsumsi_terpilih += nilai
    return prioritas

def rata_rata_jam(jam_per_unit):
    return sum(jam_per_unit) / len(jam_per_unit) if jam_per_unit else 0.0


def format_jam_per_unit(jam, jumlah):
    daftar = normalisasi_jam_per_unit(jam, jumlah)
    return "; ".join(f"Unit {i}: {waktu:g} jam" for i, waktu in enumerate(daftar, 1))


def input_jam_per_unit(jumlah, key_awal, jam_default):
    """Simpan durasi semua unit, tetapi tampilkan maksimal 25 input per halaman.

    Streamlit tidak perlu merender 26-100 widget sekaligus. Jam pada halaman
    lain tetap tersimpan di session_state dan ikut dihitung dalam total kWh.
    """
    jumlah = max(1, int(jumlah))
    penyimpanan = f"{key_awal}_data_jam_per_unit"
    jam_tersimpan = st.session_state.get(penyimpanan, jam_default)
    hasil = normalisasi_jam_per_unit(jam_tersimpan, jumlah)

    st.markdown("**Jam penggunaan masing-masing unit per hari**")
    st.caption(
        f"Total {jumlah} unit. Tiap unit boleh menggunakan jam yang berbeda "
        "(0–24 jam/hari)."
    )

    batas_per_halaman = 25
    total_halaman = (jumlah + batas_per_halaman - 1) // batas_per_halaman
    if total_halaman > 1:
        halaman = st.selectbox(
            "Kelompok input jam penggunaan",
            options=list(range(total_halaman)),
            format_func=lambda h: (
                f"Unit {h * batas_per_halaman + 1}–"
                f"{min((h + 1) * batas_per_halaman, jumlah)} "
                f"(halaman {h + 1} dari {total_halaman})"
            ),
            key=f"{key_awal}_halaman_jam",
        )
        st.info(
            "Input ditampilkan per 25 unit agar aplikasi tetap ringan. "
            "Jam dari halaman lain tetap disimpan dan dihitung."
        )
    else:
        halaman = 0

    awal = halaman * batas_per_halaman
    akhir = min(awal + batas_per_halaman, jumlah)
    for awal_baris in range(awal, akhir, 3):
        kolom = st.columns(3)
        for offset, container in enumerate(kolom):
            index = awal_baris + offset
            if index >= akhir:
                break
            with container:
                jam = st.number_input(
                    f"Unit {index + 1} (jam/hari)",
                    min_value=0.0,
                    max_value=24.0,
                    value=float(hasil[index]),
                    step=0.5,
                    key=f"{key_awal}_jam_{index + 1}",
                )
                hasil[index] = float(jam)

    # Kunci data biasa, bukan key widget, sehingga tidak dihapus otomatis
    # saat pengguna berpindah ke halaman unit lainnya.
    st.session_state[penyimpanan] = list(hasil)
    if total_halaman > 1:
        st.caption(
            f"Menampilkan unit {awal + 1}–{akhir} dari {jumlah}. "
            f"Jumlah jam seluruh unit: {sum(hasil):g} jam/hari."
        )
    return hasil

def kategori_ike(ike):
    if ike < 10:
        return "HEMAT", "Nilai IKE berada di bawah 10 kWh/m²/bulan."
    return "TIDAK HEMAT", "Nilai IKE mencapai atau melebihi 10 kWh/m²/bulan."

def kategori_visual(ike):
    if ike <= 5:
        return "Sangat hemat"
    if ike < 10:
        return "Hemat"
    if ike <= 15:
        return "Tidak hemat"
    return "Sangat tidak hemat"

def tambah_alat(item):
    item = dict(item)
    item.setdefault("_uid", uuid4().hex)
    st.session_state.alat_terpilih.append(item)
    st.session_state.hasil_perbandingan = None


def get_selected_df():
    if not st.session_state.alat_terpilih:
        return pd.DataFrame()
    # Dukungan terhadap daftar lama yang dibuat sebelum pembaruan ini.
    for item in st.session_state.alat_terpilih:
        item.setdefault("_uid", uuid4().hex)
        jam = normalisasi_jam_per_unit(
            item.get("Jam per Unit", item.get("Jam/Hari", 0.0)),
            item.get("Jumlah", 1),
        )
        item["Jam per Unit"] = jam
        item["Jam/Hari"] = round(rata_rata_jam(jam), 2)
    df = pd.DataFrame(st.session_state.alat_terpilih)
    df["Rincian Jam/Unit"] = df.apply(
        lambda r: format_jam_per_unit(r["Jam per Unit"], r["Jumlah"]), axis=1
    )
    return df


def buat_pdf_ringkasan(df, luas_rumah, tarif, total_kwh, total_biaya, ike, kategori, saran):
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=1.6 * cm,
        leftMargin=1.6 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=16,
        leading=20,
        textColor=colors.HexColor("#173D24"),
        spaceAfter=12,
    )
    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#173D24"),
        spaceBefore=10,
        spaceAfter=6,
    )
    normal_style = ParagraphStyle(
        "CustomNormal",
        parent=styles["Normal"],
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#243326"),
    )

    story = []
    story.append(Paragraph("Ringkasan Hasil Simulasi Penggunaan Listrik Rumah Tangga", title_style))
    story.append(Paragraph(f"Tanggal simulasi: {datetime.now().strftime('%d-%m-%Y %H:%M')}", normal_style))
    story.append(Spacer(1, 8))

    ringkasan_data = [
        ["Luas rumah/ruangan", f"{luas_rumah:.2f} m²"],
        ["Tarif listrik", f"{rupiah(tarif)} per kWh"],
        ["Total konsumsi", f"{total_kwh:.2f} kWh/bulan"],
        ["Estimasi biaya", f"{rupiah(total_biaya)} per bulan"],
        ["Nilai IKE", f"{ike:.2f} kWh/m²/bulan"],
        ["Kategori", kategori],
    ]

    table = Table(ringkasan_data, colWidths=[6 * cm, 10 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF7ED")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#173D24")),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#C9D9CB")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, colors.HexColor("#F7FAF6")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(table)

    story.append(Paragraph("Daftar Alat yang Dimasukkan", heading_style))
    if df.empty:
        story.append(Paragraph("Belum ada alat yang ditambahkan.", normal_style))
    else:
        # Setiap unit menjadi satu baris: tabel dapat berpindah halaman
        # tanpa error jika satu alat berisi lebih dari 25/50/100 unit.
        alat_data = [["No", "Alat", "Kapasitas", "Watt", "Unit", "Jam/Hari", "kWh/Bulan"]]
        for i, (_, row) in enumerate(df.iterrows(), start=1):
            jumlah_unit = int(row["Jumlah"])
            jam_unit = normalisasi_jam_per_unit(row["Jam per Unit"], jumlah_unit)
            for no_unit, jam in enumerate(jam_unit, start=1):
                konsumsi_unit = (
                    float(row["Watt Dipakai"]) * float(row["Faktor Aktif"])
                    * float(jam) * float(row["Hari/Bulan"]) / 1000
                )
                alat_data.append([
                    str(i),
                    Paragraph(str(row["Nama Alat"]), normal_style),
                    Paragraph(str(row["Kapasitas/Satuan"]), normal_style),
                    f"{float(row['Watt Dipakai']):g}",
                    f"{no_unit}/{jumlah_unit}",
                    f"{jam:g}",
                    f"{konsumsi_unit:.2f}",
                ])

        alat_table = Table(
            alat_data,
            colWidths=[0.8*cm, 3.5*cm, 3.5*cm, 1.7*cm, 1.5*cm, 2.3*cm, 2.5*cm],
            repeatRows=1,
        )
        alat_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#26903C")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 7.5),
            ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#C9D9CB")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("ROWBACKGROUNDS", (1, 1), (-1, -1), [colors.white, colors.HexColor("#F7FAF6")]),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        story.append(alat_table)

    story.append(Paragraph("Saran Penghematan", heading_style))
    for item in saran:
        story.append(Paragraph(f"• {item}", normal_style))

    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "Catatan: Daya alat pada database merupakan estimasi untuk simulasi edukatif. "
        "Jika pengguna mengetahui daya aktual dari label alat, nilai watt dapat disesuaikan melalui mode custom.",
        normal_style
    ))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()

def build_suggestions(df, ike):
    if df.empty:
        return ["Tambahkan beberapa alat listrik rumah tangga terlebih dahulu agar saran penghematan dapat ditampilkan."]

    suggestions = []
    top = df.sort_values("Konsumsi (kWh/Bulan)", ascending=False).iloc[0]
    suggestions.append(
        f"Konsumsi terbesar berasal dari {top['Nama Alat']} ({top['Kapasitas/Satuan']}) sebesar "
        f"{top['Konsumsi (kWh/Bulan)']:.2f} kWh/bulan. Prioritaskan evaluasi pada alat ini."
    )

    names = " ".join(df["Nama Alat"].astype(str).str.lower().tolist())
    kelompok = " ".join(df["Kelompok"].astype(str).str.lower().tolist())

    if "ac" in names or "pendingin" in kelompok:
        suggestions.append("Untuk AC/pendingin, coba kurangi durasi pemakaian, gunakan suhu sekitar 24–26°C, dan pastikan ruangan tertutup saat AC menyala.")
    if "lampu" in names:
        suggestions.append("Untuk penerangan, matikan lampu pada ruangan kosong dan manfaatkan cahaya alami pada siang hari.")
    if "kulkas" in names or "freezer" in names:
        suggestions.append("Untuk kulkas/freezer, jangan terlalu sering membuka pintu terlalu lama dan atur suhu sesuai kebutuhan.")
    if "rice cooker" in names or "magic com" in names:
        suggestions.append("Untuk rice cooker/magic com, hindari mode warm terlalu lama karena tetap menambah konsumsi energi.")
    if "water heater" in names or "pemanas" in kelompok:
        suggestions.append("Untuk pemanas air, gunakan seperlunya karena alat ini umumnya memiliki daya besar.")
    if "setrika" in names:
        suggestions.append("Gunakan setrika secara sekaligus untuk beberapa pakaian agar waktu pemakaian lebih efisien.")
    if "charger" in names or "standby" in names:
        suggestions.append("Cabut charger dan perangkat standby yang tidak digunakan karena tetap dapat memakai listrik walaupun kecil.")

    if ike >= 10:
        suggestions.append("Karena IKE masuk kategori tidak hemat, coba kurangi jam penggunaan alat terbesar lalu bandingkan hasilnya kembali.")
    else:
        suggestions.append("Nilai IKE masih hemat. Pertahankan kebiasaan mematikan perangkat listrik yang tidak digunakan.")

    return suggestions

# =========================================================
# HERO
# =========================================================
st.markdown("""
<div class="hero">
    <div class="hero-title"> Simulasi Penggunaan Listrik Rumah Tangga</div>
    <div class="hero-subtitle">
        Pilih beberapa alat listrik yang digunakan di rumah, masukkan jumlah unit dan jam pemakaian tiap unit,
        lalu sistem akan menjumlahkan seluruh konsumsi alat untuk menghitung total kWh, estimasi biaya,
        kategori hemat/tidak hemat, dan saran penghematan. Perhitungan kategori menggunakan dasar IKE
        yang dijelaskan pada bagian petunjuk simulasi.
    </div>
    <span class="badge">Bisa tambah banyak alat</span>
    <span class="badge">Berdasarkan database alat</span>
    <span class="badge">Pengguna tidak wajib tahu watt</span>
    <span class="badge">Kategori dihitung dari total alat</span>
</div>
""", unsafe_allow_html=True)

st.info(
    "Petunjuk: Tambahkan alat listrik yang digunakan di rumah ke dalam daftar. "
    "Setelah selesai melihat hasil simulasi, tutup tab simulasi ini atau klik tab media interaktif "
    "yang masih terbuka di browser."
)

with st.expander("Cara kerja dan formulasi simulasi", expanded=False):
    st.write(
        "Simulasi ini menggunakan sistem daftar alat. Pengguna dapat menambahkan beberapa alat listrik "
        "yang digunakan di rumah, kemudian sistem menjumlahkan konsumsi seluruh alat tersebut. "
        "Hasil akhir berupa total konsumsi energi, estimasi biaya, nilai IKE, kategori hemat atau tidak hemat, "
        "serta saran penghematan."
    )

    st.markdown("#### 1. Konsumsi energi listrik tiap alat")
    st.latex(r"E_i = \frac{P_i \times F_i \times d_i \times \sum_{j=1}^{N_i} t_{ij}}{1000}")
    st.markdown(
        """
        <div class="note-box">
            <b>Keterangan:</b><br>
            <b>E<sub>i</sub></b> = energi listrik alat ke-i per bulan (kWh/bulan)<br>
            <b>P<sub>i</sub></b> = daya alat listrik ke-i (Watt)<br>
            <b>F<sub>i</sub></b> = faktor aktif alat<br>
            <b>N<sub>i</sub></b> = jumlah unit alat<br>
            <b>t<sub>ij</sub></b> = lama penggunaan unit ke-j dari alat ke-i per hari (jam/hari)<br>
            <b>Σ</b> = penjumlahan jam penggunaan seluruh unit alat tersebut<br>
            <b>d<sub>i</sub></b> = jumlah hari penggunaan dalam satu bulan (hari/bulan)<br>
            <b>1000</b> = faktor konversi dari Wh ke kWh
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("#### 2. Total konsumsi energi listrik bulanan")
    st.latex(r"E_m = \sum_{i=1}^{n} E_i")
    st.markdown(
        """
        <div class="note-box">
            <b>Keterangan:</b><br>
            <b>E<sub>m</sub></b> = total energi listrik per bulan (kWh/bulan)<br>
            <b>E<sub>i</sub></b> = energi listrik alat ke-i per bulan (kWh/bulan)<br>
            <b>n</b> = jumlah alat listrik yang dimasukkan pengguna
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("#### 3. Intensitas Konsumsi Energi")
    st.latex(r"IKE = \frac{E_m}{A}")
    st.markdown(
        """
        <div class="note-box">
            <b>Keterangan:</b><br>
            <b>IKE</b> = Intensitas Konsumsi Energi (kWh/m²/bulan)<br>
            <b>E<sub>m</sub></b> = total energi listrik per bulan (kWh/bulan)<br>
            <b>A</b> = luas rumah atau ruangan (m²)
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("#### 4. Estimasi biaya listrik")
    st.latex(r"B_m = E_m \times T")
    st.markdown(
        """
        <div class="note-box">
            <b>Keterangan:</b><br>
            <b>B<sub>m</sub></b> = estimasi biaya listrik per bulan (Rp/bulan)<br>
            <b>E<sub>m</sub></b> = total energi listrik per bulan (kWh/bulan)<br>
            <b>T</b> = tarif listrik per kWh (Rp/kWh)
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("#### 5. Dasar acuan perhitungan")
    st.markdown(
        """
        <div class="soft-box">
            Dasar perhitungan dalam simulasi ini menggunakan konsep daya dan konsumsi energi listrik.
            Total daya nominal diperoleh dari penjumlahan daya setiap peralatan berdasarkan jumlah unitnya.
            Konsumsi energi listrik dihitung dengan menjumlahkan lama penggunaan masing-masing unit alat,
            lalu memperhitungkan daya, faktor aktif, dan jumlah hari pemakaian; hasilnya dikonversi dari Wh ke kWh. Perhitungan
            Intensitas Konsumsi Energi (IKE) dilakukan dengan membandingkan konsumsi energi listrik bulanan
            terhadap luas rumah, sedangkan estimasi biaya dihitung berdasarkan konsumsi energi dan tarif
            listrik yang digunakan sesuai golongan pelanggan.
            <br><br>
            Konsep IKE sejalan dengan Permen ESDM Nomor 3 Tahun 2025 tentang Konservasi Energi oleh Pemerintah
            dan Pemerintah Daerah. Prinsip efisiensi energi bangunan didukung oleh Permen PUPR Nomor 21
            Tahun 2021 tentang Penilaian Kinerja Bangunan Gedung Hijau, sedangkan prinsip pengelolaan energi
            sejalan dengan Permen ESDM Nomor 8 Tahun 2025 tentang Manajemen Energi. Adapun penggolongan tarif
            listrik mengacu pada Permen ESDM Nomor 7 Tahun 2024 tentang Tarif Tenaga Listrik yang Disediakan
            oleh PT PLN (Persero).
            <br><br>
            Dalam penelitian ini, IKE digunakan sebagai pendekatan simulasi edukatif pada lingkup rumah
            tangga. Kategori hemat atau tidak hemat ditentukan berdasarkan kriteria penelitian sesuai
            masukan validator materi, bukan berdasarkan klasifikasi resmi dalam Permen ESDM Nomor 3 Tahun
            2025. Hasil simulasi bertujuan membantu pengguna memahami konsumsi energi dan estimasi biaya
            listrik, bukan sebagai hasil audit energi profesional maupun tagihan resmi PLN.
        </div>
        """,
        unsafe_allow_html=True
    )

    # CATATAN KETERBATASAN DAN REFERENSI
    # Teks ini bersifat statis: tautan dapat dibuka untuk pemeriksaan mandiri,
    # tetapi aplikasi tidak memantau perubahan peraturan atau tarif secara otomatis.
    st.markdown(
        """
        <div class="info-box" role="note">
            <strong>Catatan Penggunaan dan Pembaruan Informasi</strong><br>
            Simulasi ini merupakan media edukasi yang menggunakan konsep perhitungan
            energi listrik, referensi peraturan yang digunakan dalam penelitian,
            serta kriteria penilaian penelitian. Data tarif dan referensi yang
            digunakan aplikasi <strong>tidak diperbarui secara otomatis</strong>
            ketika ada perubahan kebijakan, tarif, atau peraturan. Hasil perhitungan
            bersifat estimasi, bukan tagihan resmi PLN maupun hasil audit energi.
            Periksa sumber resmi di bawah ini untuk mengetahui informasi terbaru.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Gunakan toggle, bukan expander di dalam expander (Streamlit tidak mendukung nesting expander).
    tampilkan_rujukan = st.toggle(
        "Tampilkan referensi peraturan dan informasi tarif resmi",
        value=False,
        key="tampilkan_referensi_resmi_simulasi",
    )
    if tampilkan_rujukan:
        st.markdown(
            """\
Tautan berikut merupakan **referensi yang digunakan dalam penelitian**
dan sumber informasi tarif. Periksa apakah terdapat perubahan,
pencabutan, atau aturan pengganti pada situs resminya.

- **Konservasi energi:** [Permen ESDM Nomor 3 Tahun 2025](https://peraturan.bpk.go.id/Details/317655/permen-esdm-no-3-tahun-2025) — konservasi energi oleh pemerintah dan pemerintah daerah.
- **Manajemen energi:** [Permen ESDM Nomor 8 Tahun 2025](https://jdih.esdm.go.id/dokumen/view?id=2558).
- **Kinerja bangunan hijau:** [Permen PUPR Nomor 21 Tahun 2021](https://peraturan.bpk.go.id/Details/217002/permen-pupr-no-21-tahun-2021).
- **Dasar tarif tenaga listrik:** [Permen ESDM Nomor 7 Tahun 2024](https://jdih.esdm.go.id/dokumen/view?id=2456).
- **Informasi penyesuaian tarif:** [Halaman resmi PLN](https://www.pln.co.id/pelanggan-id/tarif-tenaga-listrik-id/penyesuaian-tarif-id).

**Tips edukasi:** Bandingkan golongan dan tarif pada aplikasi dengan
informasi resmi yang berlaku untuk pelanggan Anda. Jika berbeda,
sesuaikan kolom **Tarif yang dipakai (Rp/kWh)** sebelum menghitung.
"""
        )
        st.caption(
            "Tautan menyediakan akses untuk pemeriksaan mandiri; membuka tautan "
            "tidak mengubah database, rumus, ataupun nilai tarif aplikasi secara otomatis. "
            "Batas IKE 10 kWh/m²/bulan adalah kriteria dalam penelitian, "
            "bukan batas resmi yang ditetapkan oleh keempat peraturan tersebut."
        )

# =========================================================
# DATA RUMAH
# =========================================================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.markdown('<div class="section-title">1. Data Rumah</div>', unsafe_allow_html=True)
st.markdown('<div class="section-caption">Masukkan luas rumah/ruangan. Luas ini menjadi dasar pembagi untuk menghitung IKE.</div>', unsafe_allow_html=True)

tarif_options = []
tarif_map = {}
for _, r in df_tarif.iterrows():
    label = f"{r['Golongan']} - {r['Daya']} ({rupiah(r['Tarif Rp/kWh'])}/kWh)"
    tarif_options.append(label)
    tarif_map[label] = float(r["Tarif Rp/kWh"])

default_label = None
for opt in tarif_options:
    if "1.300" in opt or "2.200" in opt:
        default_label = opt
        break
if default_label is None and tarif_options:
    default_label = tarif_options[0]

data_rumah_dikunci = st.session_state.kondisi_awal is not None

col_home1, col_home2, col_home3 = st.columns([1, 1.35, 1])
with col_home1:
    luas_rumah = st.number_input(
        "Luas rumah/ruangan (m²)",
        min_value=1.0,
        max_value=1000.0,
        value=36.0,
        step=1.0,
        disabled=data_rumah_dikunci,
        help="Luas rumah dikunci setelah kondisi awal disimpan agar perbandingan IKE menggunakan dasar yang sama."
    )
with col_home2:
    tarif_label = st.selectbox(
        "Pilih golongan tarif listrik",
        tarif_options,
        index=tarif_options.index(default_label),
        disabled=data_rumah_dikunci,
        help="Golongan tarif dikunci setelah kondisi awal disimpan agar perbandingan biaya tetap setara."
    )
with col_home3:
    tarif_manual = st.number_input(
        "Tarif yang dipakai (Rp/kWh)",
        min_value=0.0,
        max_value=10000.0,
        value=tarif_map[tarif_label],
        step=50.0,
        disabled=data_rumah_dikunci,
        help="Tarif dikunci setelah kondisi awal disimpan agar perbandingan biaya menggunakan tarif yang sama."
    )

if data_rumah_dikunci:
    st.caption(
        "Luas rumah dan tarif dikunci selama skenario perbandingan berlangsung. "
        "Hapus kondisi awal jika ingin mengubah data rumah."
    )

st.markdown("""
<div class="info-box">
    <b>Batas kategori:</b> IKE &lt; 10 kWh/m²/bulan = hemat, sedangkan IKE ≥ 10 kWh/m²/bulan = tidak hemat.
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# TAMBAH ALAT
# =========================================================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.markdown('<div class="section-title">2. Tambahkan Alat ke Daftar Rumah</div>', unsafe_allow_html=True)
st.markdown('<div class="section-caption">Ulangi langkah ini sampai alat yang digunakan di rumah sudah masuk ke daftar. Pengguna dapat mencari alat langsung, memilih berdasarkan kategori, atau menambahkan alat manual jika belum tersedia.</div>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["Pilih dari database alat", "Input alat manual", "Lihat database alat"])

with tab1:
    mode_pilih = st.radio(
        "Metode memilih alat",
        ["Cari alat langsung", "Pilih berdasarkan kategori"],
        horizontal=True,
        help="Gunakan fitur cari jika ingin menemukan alat lebih cepat. Gunakan kategori jika ingin menjelajahi alat berdasarkan kelompok."
    )

    if mode_pilih == "Cari alat langsung":
        kata_kunci = st.text_input(
            "Cari nama alat atau kapasitas",
            placeholder="Contoh: AC 1 PK, lampu LED 10 watt, kulkas 2 pintu, TV 43 inch, setrika"
        )

        df_cari = df_alat.copy()
        df_cari["Label Pencarian"] = (
            df_cari["Kelompok"].astype(str) + " — " +
            df_cari["Nama Alat"].astype(str) + " — " +
            df_cari["Kapasitas/Satuan"].astype(str)
        )

        if kata_kunci.strip():
            keywords = kata_kunci.lower().split()
            mask = df_cari["Label Pencarian"].str.lower().apply(
                lambda text: all(k in text for k in keywords)
            )
            df_cari = df_cari[mask].copy()

        if df_cari.empty:
            st.warning("Alat tidak ditemukan. Coba kata kunci lain atau gunakan tab Input alat manual.")
            st.stop()

        alat_labels = df_cari["Label Pencarian"].tolist()
        alat_label = st.selectbox(
            "Pilih hasil pencarian",
            alat_labels,
            help="Jika daftar masih terlalu banyak, ketik kata kunci yang lebih spesifik."
        )
        row_index = alat_labels.index(alat_label)
        row = df_cari.iloc[row_index]

    else:
        c1, c2 = st.columns([1, 1])
        with c1:
            kelompok_list = sorted(df_alat["Kelompok"].dropna().unique().tolist())
            kelompok = st.selectbox("Kategori/kelompok alat", kelompok_list)
        with c2:
            df_kel = df_alat[df_alat["Kelompok"] == kelompok].copy()
            alat_labels = (
                df_kel["Nama Alat"].astype(str) + " — " + df_kel["Kapasitas/Satuan"].astype(str)
            ).tolist()
            alat_label = st.selectbox("Pilih alat dan kapasitas/varian", alat_labels)

        row_index = alat_labels.index(alat_label)
        row = df_kel.iloc[row_index]

    c3, c4, c5, c6 = st.columns(4)
    with c3:
        mode_watt = st.selectbox(
            "Mode watt",
            [
                "Estimasi daya umum / rekomendasi",
                "Estimasi daya rendah / watt minimum",
                "Estimasi daya tinggi / watt maksimum",
                "Custom sesuai label alat",
            ]
        )
    with c4:
        watt_default = pilih_watt(row, mode_watt, row["Watt Umum"])

        if mode_watt == "Custom sesuai label alat":
            watt_custom = st.number_input(
                "Daya watt yang dipakai",
                min_value=1.0,
                max_value=10000.0,
                value=float(watt_default),
                step=1.0,
                help="Masukkan daya aktual sesuai label atau nameplate alat."
            )
        else:
            watt_custom = st.number_input(
                "Daya watt yang dipakai",
                min_value=1.0,
                max_value=10000.0,
                value=float(watt_default),
                step=1.0,
                disabled=True,
                key=f"watt_estimasi_{row.name}_{mode_watt}"
            )
    with c5:
        jumlah = st.number_input("Jumlah unit", min_value=1, max_value=100, value=1, step=1)
    with c6:
        hari = st.number_input("Hari penggunaan/bulan", min_value=1, max_value=31, value=30, step=1)

    faktor_aktif = safe_float(row["Faktor Aktif Saran"], 1)
    jam_default = min(max(safe_float(row["Jam Default/Hari"], 2), 0), 24)
    jam_per_unit = input_jam_per_unit(
        int(jumlah), f"database_{row.name}", jam_default
    )

    watt_pakai = pilih_watt(row, mode_watt, watt_custom)
    kwh_preview = hitung_kwh(watt_pakai, faktor_aktif, jumlah, jam_per_unit, hari)

    st.markdown(
        f"""
        <div class="soft-box">
            <b>Informasi alat:</b><br>
            Nama alat: <b>{row['Nama Alat']}</b><br>
            Kapasitas/satuan: <b>{row['Kapasitas/Satuan']}</b><br>
            Estimasi daya rendah–umum–tinggi: <b>{row['Watt Min']} W – {row['Watt Umum']} W – {row['Watt Maks']} W</b><br>
            Faktor aktif bawaan: <b>{faktor_aktif}</b><br>
            Keterangan: {row['Keterangan Untuk Simulasi']}<br>
            Pratinjau konsumsi jika ditambahkan: <b>{kwh_preview:.2f} kWh/bulan</b>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("+ Tambahkan alat ini ke daftar rumah", use_container_width=True):
        tambah_alat({
            "Sumber": "Database",
            "Kelompok": row["Kelompok"],
            "Nama Alat": row["Nama Alat"],
            "Kapasitas/Satuan": row["Kapasitas/Satuan"],
            "Mode Watt": mode_watt,
            "Watt Dipakai": round(watt_pakai, 2),
            "Faktor Aktif": round(faktor_aktif, 3),
            "Jumlah": int(jumlah),
            "Jam per Unit": list(jam_per_unit),
            "Jam/Hari": round(rata_rata_jam(jam_per_unit), 2),
            "Hari/Bulan": int(hari),
            "Konsumsi (kWh/Bulan)": round(kwh_preview, 2),
            "Keterangan": row["Keterangan Untuk Simulasi"],
        })
        st.success(f"{row['Nama Alat']} berhasil ditambahkan. Silakan tambahkan alat lain jika masih ada.")

with tab2:
    st.write("Gunakan bagian ini jika alat pengguna tidak tersedia pada database.")
    m1, m2, m3 = st.columns([1, 1, 1])
    with m1:
        manual_nama = st.text_input("Nama alat manual", placeholder="Contoh: Mesin aquarium besar")
    with m2:
        manual_kapasitas = st.text_input("Kapasitas/keterangan", placeholder="Contoh: 1 unit / ukuran sedang")
    with m3:
        manual_kelompok = st.selectbox("Kategori alat manual", ["Alat tambahan/manual"] + sorted(df_alat["Kelompok"].dropna().unique().tolist()))

    m4, m5, m7 = st.columns(3)
    with m4:
        manual_watt = st.number_input("Daya sesuai label alat (watt)", min_value=1.0, max_value=10000.0, value=100.0, step=1.0)
    with m5:
        manual_jumlah = st.number_input("Jumlah unit manual", min_value=1, max_value=100, value=1, step=1)
    with m7:
        manual_hari = st.number_input("Hari penggunaan manual/bulan", min_value=1, max_value=31, value=30, step=1)

    manual_jam_per_unit = input_jam_per_unit(int(manual_jumlah), "manual", 1.0)

    manual_faktor = st.slider(
        "Faktor aktif manual",
        min_value=0.1,
        max_value=1.0,
        value=1.0,
        step=0.05,
        help="Gunakan 1.0 jika alat bekerja terus saat menyala. Untuk alat kompresor/otomatis, nilainya bisa lebih kecil."
    )

    manual_kwh = hitung_kwh(manual_watt, manual_faktor, manual_jumlah, manual_jam_per_unit, manual_hari)
    st.caption(f"Pratinjau konsumsi alat manual: {manual_kwh:.2f} kWh/bulan")

    if st.button("+ Tambahkan alat manual ke daftar rumah", use_container_width=True):
        if not manual_nama.strip():
            st.error("Nama alat manual belum diisi.")
        else:
            tambah_alat({
                "Sumber": "Manual",
                "Kelompok": manual_kelompok,
                "Nama Alat": manual_nama.strip(),
                "Kapasitas/Satuan": manual_kapasitas.strip() if manual_kapasitas.strip() else "-",
                "Mode Watt": "Custom manual",
                "Watt Dipakai": round(manual_watt, 2),
                "Faktor Aktif": round(manual_faktor, 3),
                "Jumlah": int(manual_jumlah),
                "Jam per Unit": list(manual_jam_per_unit),
                "Jam/Hari": round(rata_rata_jam(manual_jam_per_unit), 2),
                "Hari/Bulan": int(manual_hari),
                "Konsumsi (kWh/Bulan)": round(manual_kwh, 2),
                "Keterangan": "Alat ditambahkan manual oleh pengguna.",
            })
            st.success(f"{manual_nama} berhasil ditambahkan ke daftar.")

with tab3:
    st.write("Database alat yang digunakan pada simulasi.")
    st.dataframe(
        df_alat[[
            "Kelompok", "Nama Alat", "Kapasitas/Satuan", "Watt Min", "Watt Umum", "Watt Maks",
            "Faktor Aktif Saran", "Jam Default/Hari", "Keterangan Untuk Simulasi"
        ]],
        use_container_width=True,
        hide_index=True
    )
    st.caption(f"Jumlah data alat pada database: {len(df_alat)} baris. Jika alat belum tersedia, gunakan tab Input alat manual.")

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# DAFTAR ALAT TERPILIH
# =========================================================
df_selected = get_selected_df()

st.markdown('<div class="section">', unsafe_allow_html=True)
st.markdown('<div class="section-title">3. Daftar Alat yang Sudah Dimasukkan</div>', unsafe_allow_html=True)
st.markdown('<div class="section-caption">Kategori hemat/tidak hemat akan dihitung dari total seluruh alat pada daftar ini.</div>', unsafe_allow_html=True)

if df_selected.empty:
    st.warning("Belum ada alat yang ditambahkan. Tambahkan beberapa alat rumah tangga terlebih dahulu.")
else:
    st.caption(
        "Ubah watt dan hari pemakaian melalui tabel. Jumlah unit serta jam tiap unit "
        "diatur pada bagian di bawah tabel. Tekan 'Terapkan Perubahan Daftar' untuk menghitung ulang."
    )

    kolom_editor = [
        "Kelompok", "Nama Alat", "Kapasitas/Satuan", "Watt Dipakai", "Faktor Aktif",
        "Jumlah", "Rincian Jam/Unit", "Hari/Bulan", "Konsumsi (kWh/Bulan)"
    ]

    df_editor = st.data_editor(
        df_selected[kolom_editor],
        use_container_width=True,
        hide_index=True,
        disabled=[
            "Kelompok", "Nama Alat", "Kapasitas/Satuan", "Faktor Aktif",
            "Jumlah", "Rincian Jam/Unit", "Konsumsi (kWh/Bulan)"
        ],
        column_config={
            "Watt Dipakai": st.column_config.NumberColumn(
                "Watt Dipakai", min_value=1.0, max_value=10000.0, step=1.0, format="%.2f"
            ),
            "Jumlah": st.column_config.NumberColumn("Jumlah Unit"),
            "Rincian Jam/Unit": st.column_config.TextColumn("Jam tiap unit (jam/hari)"),
            "Hari/Bulan": st.column_config.NumberColumn(
                "Hari/Bulan", min_value=1, max_value=31, step=1
            ),
            "Konsumsi (kWh/Bulan)": st.column_config.NumberColumn(
                "Konsumsi (kWh/Bulan)", format="%.2f"
            ),
        },
        key="editor_daftar_alat"
    )

    pengaturan_unit = []
    with st.expander("Ubah jumlah unit dan jam masing-masing unit", expanded=True):
        for i, item in enumerate(st.session_state.alat_terpilih):
            uid = item["_uid"]
            st.markdown(f"**{i + 1}. {item['Nama Alat']} — {item['Kapasitas/Satuan']}**")
            jumlah_baru = st.number_input(
                f"Jumlah unit alat {i + 1}",
                min_value=1,
                max_value=100,
                value=int(item["Jumlah"]),
                step=1,
                key=f"edit_jumlah_{uid}",
            )
            jam_baru = input_jam_per_unit(
                int(jumlah_baru),
                f"edit_{uid}",
                item.get("Jam per Unit", item.get("Jam/Hari", 0.0)),
            )
            pengaturan_unit.append((int(jumlah_baru), jam_baru))
            if i < len(st.session_state.alat_terpilih) - 1:
                st.divider()

    if st.button("Terapkan Perubahan Daftar", use_container_width=True, type="primary"):
        daftar_baru = []
        for i, edited_row in df_editor.iterrows():
            item_asli = dict(st.session_state.alat_terpilih[i])
            jumlah_baru, jam_baru = pengaturan_unit[i]
            watt_baru = max(1.0, safe_float(edited_row["Watt Dipakai"], 1.0))
            hari_baru = min(31, max(1, int(safe_float(edited_row["Hari/Bulan"], 1))))
            faktor_baru = safe_float(item_asli.get("Faktor Aktif", 1.0), 1.0)

            item_asli["Watt Dipakai"] = round(watt_baru, 2)
            item_asli["Jumlah"] = jumlah_baru
            item_asli["Jam per Unit"] = list(jam_baru)
            item_asli["Jam/Hari"] = round(rata_rata_jam(jam_baru), 2)
            item_asli["Hari/Bulan"] = hari_baru
            item_asli["Konsumsi (kWh/Bulan)"] = round(
                hitung_kwh(watt_baru, faktor_baru, jumlah_baru, jam_baru, hari_baru), 2
            )
            daftar_baru.append(item_asli)

        st.session_state.alat_terpilih = daftar_baru
        st.session_state.hasil_perbandingan = None
        st.rerun()

    d1, d2 = st.columns([2, 1])
    with d1:
        idx = st.selectbox(
            "Pilih alat yang ingin dihapus",
            options=list(range(len(df_selected))),
            format_func=lambda i: f"{i+1}. {df_selected.iloc[i]['Nama Alat']} — {df_selected.iloc[i]['Kapasitas/Satuan']}"
        )
    with d2:
        st.write("")
        st.write("")
        if st.button("Hapus alat", use_container_width=True):
            st.session_state.alat_terpilih.pop(idx)
            st.session_state.hasil_perbandingan = None
            st.rerun()

    if st.button("Reset semua alat", use_container_width=True):
        st.session_state.alat_terpilih = []
        st.session_state.kondisi_awal = None
        st.session_state.hasil_perbandingan = None
        st.session_state.pop("editor_daftar_alat", None)
        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# HITUNGAN UTAMA
# =========================================================
if df_selected.empty:
    total_kwh = 0.0
else:
    total_kwh = float(df_selected["Konsumsi (kWh/Bulan)"].sum())

total_biaya = total_kwh * tarif_manual
ike = total_kwh / luas_rumah if luas_rumah > 0 else 0
cat, cat_note = kategori_ike(ike)
vis_cat = kategori_visual(ike)

# =========================================================
# HASIL
# =========================================================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.markdown('<div class="section-title">4. Hasil Simulasi Berdasarkan Seluruh Daftar Alat</div>', unsafe_allow_html=True)
st.markdown('<div class="section-caption">Hasil ini bukan dari satu alat, tetapi dari akumulasi seluruh alat yang sudah ditambahkan pengguna.</div>', unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Total Konsumsi</div>
        <div class="metric-value">{total_kwh:.2f}</div>
        <div class="metric-note">kWh/bulan</div>
    </div>
    """, unsafe_allow_html=True)
with m2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Estimasi Biaya</div>
        <div class="metric-value">{rupiah(total_biaya)}</div>
        <div class="metric-note">per bulan</div>
    </div>
    """, unsafe_allow_html=True)
with m3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Nilai IKE</div>
        <div class="metric-value">{ike:.2f}</div>
        <div class="metric-note">kWh/m²/bulan</div>
    </div>
    """, unsafe_allow_html=True)
with m4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Kategori</div>
        <div class="metric-value">{cat}</div>
        <div class="metric-note">{vis_cat}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# SKENARIO PERBANDINGAN PENGHEMATAN
# =========================================================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.markdown('<div class="section-title">5. Skenario Perbandingan Penghematan</div>', unsafe_allow_html=True)

if df_selected.empty:
    st.markdown(
        '<div class="section-caption">Fitur perbandingan akan tersedia setelah alat ditambahkan dan hasil simulasi mencapai kategori tidak hemat.</div>',
        unsafe_allow_html=True
    )

elif st.session_state.kondisi_awal is None:
    if ike < 10:
        st.markdown(
            '<div class="section-caption">Simulasi masih berada pada kategori hemat. '
            'Anda tetap dapat menambahkan, menghapus, atau menyesuaikan alat seperti biasa. '
            'Fitur perbandingan baru akan muncul apabila nilai IKE mencapai kategori tidak hemat.</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            f'<div class="green-box">Nilai IKE saat ini {ike:.2f} kWh/m²/bulan dan masih termasuk kategori hemat.</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            '<div class="section-caption">Hasil simulasi sudah masuk kategori tidak hemat. '
            'Simpan keadaan ini sebagai kondisi awal, lalu lakukan perubahan pada daftar alat '
            'untuk melihat dampak penghematan.</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            f'<div class="red-box">Kondisi saat ini: {total_kwh:.2f} kWh/bulan, '
            f'IKE {ike:.2f} kWh/m²/bulan, kategori {cat}.</div>',
            unsafe_allow_html=True
        )

        if st.button(
            "Simpan Kondisi Tidak Hemat sebagai Kondisi Awal",
            use_container_width=True,
            type="primary"
        ):
            st.session_state.kondisi_awal = {
                "daftar_alat": df_selected.copy(),
                "luas_rumah": float(luas_rumah),
                "tarif": float(tarif_manual),
                "total_kwh": float(total_kwh),
                "total_biaya": float(total_biaya),
                "ike": float(ike),
                "kategori": cat,
            }
            st.session_state.hasil_perbandingan = None
            st.rerun()

else:
    awal = st.session_state.kondisi_awal

    st.markdown(
        '<div class="section-caption">Kondisi awal sudah disimpan. '
        'Anda tetap dapat menambah alat baru, menghapus alat, mengubah jumlah unit, jam penggunaan, '
        'hari pemakaian, atau memilih daya yang berbeda. Seluruh perubahan tersebut akan dianggap '
        'sebagai kondisi terbaru dan dibandingkan dengan kondisi awal.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="green-box"><b>Arahan skenario:</b> daftar alat tidak dikunci. '
        'Pengguna tetap dapat menambah alat untuk menguji perubahan kondisi rumah. '
        'Untuk mencoba penghematan, pengguna dapat mengurangi watt, jumlah unit, jam penggunaan, '
        'hari pemakaian, atau menghapus alat yang tidak diperlukan. Penambahan alat dapat menyebabkan '
        'konsumsi dan nilai IKE meningkat, dan hasil tersebut tetap akan ditampilkan secara objektif.</div>',
        unsafe_allow_html=True
    )

    a1, a2, a3, a4 = st.columns(4)
    with a1:
        st.metric("Konsumsi awal", f"{awal['total_kwh']:.2f} kWh")
    with a2:
        st.metric("Biaya awal", rupiah(awal["total_biaya"]))
    with a3:
        st.metric("IKE awal", f"{awal['ike']:.2f}")
    with a4:
        st.metric("Kategori awal", awal["kategori"])

    tombol_bandingkan, tombol_batal = st.columns([2, 1])

    with tombol_bandingkan:
        if st.button(
            "Bandingkan Kondisi Saat Ini dengan Kondisi Awal",
            use_container_width=True,
            type="primary"
        ):
            selisih_kwh = float(awal["total_kwh"] - total_kwh)
            selisih_biaya = float(awal["total_biaya"] - total_biaya)
            selisih_ike = float(awal["ike"] - ike)
            persen_hemat = (
                (selisih_kwh / awal["total_kwh"]) * 100
                if awal["total_kwh"] > 0 else 0.0
            )

            st.session_state.hasil_perbandingan = {
                "kwh_sekarang": float(total_kwh),
                "biaya_sekarang": float(total_biaya),
                "ike_sekarang": float(ike),
                "kategori_sekarang": cat,
                "selisih_kwh": selisih_kwh,
                "selisih_biaya": selisih_biaya,
                "selisih_ike": selisih_ike,
                "persen_hemat": float(persen_hemat),
            }

    with tombol_batal:
        if st.button("Hapus Kondisi Awal", use_container_width=True):
            st.session_state.kondisi_awal = None
            st.session_state.hasil_perbandingan = None
            st.session_state.pop("editor_daftar_alat", None)
            st.rerun()

    hasil = st.session_state.hasil_perbandingan
    if hasil is not None:
        st.markdown("#### Hasil Perbandingan")

        perbandingan_df = pd.DataFrame({
            "Indikator": ["Konsumsi listrik", "Estimasi biaya", "Nilai IKE", "Kategori"],
            "Kondisi awal": [
                f"{awal['total_kwh']:.2f} kWh/bulan",
                f"{rupiah(awal['total_biaya'])}/bulan",
                f"{awal['ike']:.2f} kWh/m²/bulan",
                awal["kategori"],
            ],
            "Kondisi saat ini": [
                f"{hasil['kwh_sekarang']:.2f} kWh/bulan",
                f"{rupiah(hasil['biaya_sekarang'])}/bulan",
                f"{hasil['ike_sekarang']:.2f} kWh/m²/bulan",
                hasil["kategori_sekarang"],
            ],
        })
        st.dataframe(perbandingan_df, use_container_width=True, hide_index=True)

        if hasil["selisih_kwh"] > 0.005:
            st.markdown(
                f'<div class="green-box">Perubahan yang dilakukan menurunkan konsumsi sebesar '
                f'<b>{hasil["selisih_kwh"]:.2f} kWh/bulan</b> '
                f'atau <b>{hasil["persen_hemat"]:.2f}%</b>. '
                f'Perkiraan biaya berkurang sebesar <b>{rupiah(hasil["selisih_biaya"])}/bulan</b>. '
                f'Nilai IKE turun dari {awal["ike"]:.2f} menjadi {hasil["ike_sekarang"]:.2f}.</div>',
                unsafe_allow_html=True
            )

            if hasil["kategori_sekarang"] == "TIDAK HEMAT":
                st.info(
                    "Konsumsi sudah menurun, tetapi hasil saat ini masih termasuk kategori tidak hemat. "
                    "Silakan lakukan penyesuaian kembali lalu tekan tombol bandingkan."
                )
            else:
                st.success(
                    "Hasil kondisi saat ini sudah berubah menjadi kategori hemat. "
                    "Pengguna tetap dapat mencoba perubahan lain jika ingin melihat skenario yang berbeda."
                )

        elif hasil["selisih_kwh"] < -0.005:
            kenaikan_kwh = abs(hasil["selisih_kwh"])
            persen_naik = abs(hasil["persen_hemat"])
            st.markdown(
                f'<div class="red-box">Kondisi saat ini justru meningkat sebesar '
                f'<b>{kenaikan_kwh:.2f} kWh/bulan</b> atau <b>{persen_naik:.2f}%</b> '
                f'dibandingkan kondisi awal. Periksa kembali jumlah alat, daya, jam, atau hari penggunaannya.</div>',
                unsafe_allow_html=True
            )
        else:
            st.info(
                "Belum terdapat perubahan konsumsi dibandingkan kondisi awal. "
                "Ubah salah satu data penggunaan alat, lalu lakukan perbandingan kembali."
            )

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# VISUALISASI
# =========================================================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.markdown('<div class="section-title">6. Visualisasi IKE dan Alat Paling Boros</div>', unsafe_allow_html=True)
st.markdown('<div class="section-caption">Gauge menunjukkan IKE keseluruhan rumah. Pada grafik per unit, batang merah menandai kelompok alat prioritas yang kontribusinya mencapai batas IKE, sedangkan batang biru menunjukkan alat lainnya. Penanda wajik menunjukkan nilai konsumsi setiap unit sesuai input.</div>', unsafe_allow_html=True)

g1, g2 = st.columns([1, 1])

with g1:
    gauge_color = "#2EAD4F" if ike < 10 else "#E13A2D"
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=ike,
        number={"suffix": " kWh/m²/bulan", "font": {"size": 24}},
        title={"text": "Nilai IKE"},
        gauge={
            "shape": "angular",
            "axis": {"range": [0, 20], "tickwidth": 1},
            "bar": {"color": gauge_color},
            "bgcolor": "white",
            "borderwidth": 1,
            "bordercolor": "#DDEBDD",
            "steps": [
                {"range": [0, 5], "color": "#CFF0D5"},
                {"range": [5, 10], "color": "#8EDB9D"},
                {"range": [10, 15], "color": "#FFD56B"},
                {"range": [15, 20], "color": "#FF8A80"},
            ],
            "threshold": {
                "line": {"color": "#162317", "width": 4},
                "thickness": 0.85,
                "value": 10
            },
        }
    ))
    fig.update_layout(height=370, margin=dict(l=10, r=10, t=60, b=10), paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

    if ike < 10:
        st.markdown(f'<div class="green-box">Kategori: {cat}. {cat_note}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="red-box">Kategori: {cat}. {cat_note}</div>', unsafe_allow_html=True)

with g2:
    if df_selected.empty:
        st.info("Grafik akan tampil setelah alat ditambahkan.")
    else:
        # Identifikasi kelompok alat prioritas dengan perhitungan total kWh,
        # tanpa mengikuti urutan penambahan. Contoh: Soundbar 72 kWh dan
        # kelompok AC 504 kWh pada rumah 14 m² => AC merah, Soundbar biru.
        kelompok_prioritas = identifikasi_kelompok_prioritas_ike(
            df_selected, luas_rumah, batas_ike=10.0
        )

        # Setiap unit divisualisasikan sebagai batang tersendiri, bukan
        # satu batang gabungan untuk semua unit dari jenis alat yang sama.
        # Nilainya mengikuti watt, faktor aktif, jam masing-masing unit,
        # dan hari pemakaian yang telah tersimpan di daftar alat.
        grafik_unit = []
        for nomor_alat, (_, alat) in enumerate(df_selected.iterrows(), start=1):
            jumlah_unit = int(alat["Jumlah"])
            jam_per_unit = normalisasi_jam_per_unit(alat["Jam per Unit"], jumlah_unit)
            for nomor_unit, jam_unit in enumerate(jam_per_unit, start=1):
                konsumsi_unit = (
                    float(alat["Watt Dipakai"])
                    * float(alat["Faktor Aktif"])
                    * jam_unit
                    * float(alat["Hari/Bulan"])
                    / 1000
                )
                grafik_unit.append({
                    "Label": f"{nomor_alat}. {alat['Nama Alat']} — Unit {nomor_unit}",
                    "Nomor Alat": nomor_alat,
                    "Nama Alat": str(alat["Nama Alat"]),
                    "Kapasitas": str(alat["Kapasitas/Satuan"]),
                    "Unit": nomor_unit,
                    "Watt": float(alat["Watt Dipakai"]),
                    "Jam": float(jam_unit),
                    "Hari": int(alat["Hari/Bulan"]),
                    "Konsumsi": konsumsi_unit,
                })

        chart_df = pd.DataFrame(grafik_unit)
        # Bagi visualisasi menjadi halaman agar 26–100 unit tidak membuat
        # grafik ribuan piksel. Semua unit tetap masuk dalam perhitungan.
        batas_grafik = 25
        jumlah_batang = len(chart_df)
        halaman_grafik = (jumlah_batang + batas_grafik - 1) // batas_grafik
        if halaman_grafik > 1:
            halaman_pilih = st.selectbox(
                "Pilih kelompok unit pada grafik",
                options=list(range(halaman_grafik)),
                format_func=lambda h: (
                    f"Unit ke-{h * batas_grafik + 1}–"
                    f"{min((h + 1) * batas_grafik, jumlah_batang)} "
                    f"dari {jumlah_batang} (halaman {h + 1}/{halaman_grafik})"
                ),
                key="halaman_grafik_konsumsi_unit",
            )
            start_grafik = halaman_pilih * batas_grafik
            chart_df = chart_df.iloc[start_grafik:start_grafik + batas_grafik].copy()
            st.caption(
                "Grafik ditampilkan per 25 unit untuk menjaga keterbacaan. "
                "Seluruh unit tetap dihitung dalam total konsumsi dan IKE."
            )
        # Urut berdasarkan alat yang dimasukkan, lalu unitnya. Reverse
        # agar alat pertama tampil di baris paling atas pada Plotly.
        chart_df = chart_df.iloc[::-1].reset_index(drop=True)
        rincian_hover = chart_df[["Nama Alat", "Kapasitas", "Unit", "Watt", "Jam", "Hari"]].values

        # Setiap unit pada satu entri alat mendapat warna yang sama.
        # Merah = kelompok prioritas konsumsi penyumbang ambang IKE,
        # biru = kelompok lainnya. Bukan cap alat 'hemat' secara individual.
        warna_batang = [
            "#E13A2D" if int(nomor) in kelompok_prioritas else "#2D7DCE"
            for nomor in chart_df["Nomor Alat"]
        ]

        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(
            x=chart_df["Konsumsi"],
            y=chart_df["Label"],
            orientation="h",
            marker_color=warna_batang,
            text=chart_df["Konsumsi"].map(lambda x: f"{x:.2f} kWh"),
            textposition="outside",
            cliponaxis=False,
            customdata=rincian_hover,
            hovertemplate=(
                "<b>%{customdata[0]} — Unit %{customdata[2]}</b><br>"
                "Kapasitas: %{customdata[1]}<br>"
                "Daya: %{customdata[3]:.1f} W<br>"
                "Jam penggunaan: %{customdata[4]:g} jam/hari<br>"
                "Hari penggunaan: %{customdata[5]} hari/bulan<br>"
                "Konsumsi: %{x:.2f} kWh/bulan<extra></extra>"
            ),
            name="Konsumsi per unit",
        ))
        # Penanda merah ditempatkan tepat pada ujung setiap batang.
        # Ketika pengguna mengganti jam/watt/hari/jumlah unit dan
        # menerapkan perubahan, batang serta tanda akan ikut berubah.
        fig_bar.add_trace(go.Scatter(
            x=chart_df["Konsumsi"],
            y=chart_df["Label"],
            mode="markers",
            marker=dict(color="#D83131", size=10, symbol="diamond",
                        line=dict(color="#FFFFFF", width=1)),
            customdata=rincian_hover,
            hovertemplate=(
                "<b>Penanda konsumsi aktual simulasi</b><br>"
                "%{customdata[0]} — Unit %{customdata[2]}<br>"
                "Jam: %{customdata[4]:g} jam/hari<br>"
                "Konsumsi: %{x:.2f} kWh/bulan<extra></extra>"
            ),
            name="Penanda input",
        ))

        konsumsi_maks = float(chart_df["Konsumsi"].max())
        fig_bar.update_layout(
            height=max(370, 48 * len(chart_df) + 130),
            title="Konsumsi Listrik per Unit Alat",
            xaxis_title="Konsumsi energi (kWh/bulan)",
            yaxis_title="",
            xaxis=dict(range=[0, max(1.0, konsumsi_maks * 1.33)],
                       zeroline=True, gridcolor="#E2E9E1"),
            yaxis=dict(automargin=True),
            margin=dict(l=10, r=20, t=60, b=45),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="#FFFFFF",
            showlegend=False,
            hovermode="closest",
        )
        st.plotly_chart(fig_bar, use_container_width=True)
        st.caption(
            "Biru = alat lainnya; merah = kelompok alat prioritas berdasarkan "
            "kontribusi konsumsi terhadap batas IKE. Wajik merah = posisi "
            "nilai kWh tiap unit (bukan kategori). Warna dihitung dari "
            "konsumsi bulanan, bukan urutan alat ditambahkan. "
            "Kategori HEMAT/TIDAK HEMAT tetap berdasarkan total IKE rumah."
        )

        with st.expander("Mengapa warna tiap alat bisa berbeda?", expanded=False):
            st.write(
                "Warna digunakan sebagai petunjuk prioritas penghematan, "
                "**bukan** penilaian bahwa suatu alat pasti hemat atau boros. "
                "Ketika total IKE masih di bawah 10, semua batang berwarna "
                "biru. Jika total IKE mencapai atau melebihi 10, sistem "
                "mengurutkan kelompok alat dari konsumsi bulanan terbesar, "
                "kemudian menandai merah kelompok utama yang secara "
                "kumulatif mencapai batas konsumsi (10 × luas rumah). "
                "Kelompok lain tetap biru."
            )
            batas_konsumsi = 10.0 * float(luas_rumah)
            st.caption(
                f"Batas konsumsi untuk kategori penelitian: "
                f"10 × {luas_rumah:.2f} m² = "
                f"{batas_konsumsi:.2f} kWh/bulan. "
                "Batas ini merupakan kriteria penelitian, bukan "
                "klasifikasi resmi untuk setiap alat listrik."
            )
            tabel_prioritas = []
            for nomor, (_, alat) in enumerate(df_selected.iterrows(), start=1):
                tabel_prioritas.append({
                    "Alat": f"{nomor}. {alat['Nama Alat']}",
                    "Jumlah unit": int(alat["Jumlah"]),
                    "Konsumsi kelompok (kWh/bulan)": round(
                        float(alat["Konsumsi (kWh/Bulan)"]), 2
                    ),
                    "Keterangan warna": (
                        "Merah — prioritas evaluasi"
                        if nomor in kelompok_prioritas
                        else "Biru — alat lainnya"
                    ),
                })
            st.dataframe(
                pd.DataFrame(tabel_prioritas),
                use_container_width=True,
                hide_index=True,
            )
            st.caption(
                "Jika jumlah, jam, watt, hari penggunaan, atau daftar alat "
                "diubah, warna dihitung ulang mengikuti hasil simulasi. "
                "Alat berwarna biru tetap menggunakan energi listrik."
            )

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# SARAN EDUKATIF
# =========================================================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.markdown('<div class="section-title">7. Saran Penghematan</div>', unsafe_allow_html=True)
st.markdown('<div class="section-caption">Saran dibuat dari daftar alat yang dimasukkan dan alat dengan konsumsi terbesar.</div>', unsafe_allow_html=True)

for s in build_suggestions(df_selected, ike):
    st.markdown(f"- {s}")

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# UNDUH
# =========================================================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.markdown('<div class="section-title">8. Unduh Hasil Simulasi</div>', unsafe_allow_html=True)
st.markdown('<div class="section-caption">Unduh hasil simulasi dalam format PDF sebagai dokumentasi.</div>', unsafe_allow_html=True)

summary = [
    "RINGKASAN HASIL SIMULASI IKE RUMAH TANGGA",
    f"Tanggal: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
    "",
    f"Luas rumah/ruangan: {luas_rumah:.2f} m²",
    f"Tarif listrik: {rupiah(tarif_manual)} per kWh",
    f"Total konsumsi: {total_kwh:.2f} kWh/bulan",
    f"Estimasi biaya: {rupiah(total_biaya)} per bulan",
    f"Nilai IKE: {ike:.2f} kWh/m²/bulan",
    f"Kategori: {cat}",
    "",
    "Daftar alat listrik:"
]

if df_selected.empty:
    summary.append("- Belum ada alat yang ditambahkan.")
else:
    for _, row in df_selected.iterrows():
        summary.append(
            f"- {row['Nama Alat']} ({row['Kapasitas/Satuan']}) | "
            f"{row['Watt Dipakai']} W | faktor aktif {row['Faktor Aktif']} | "
            f"{row['Jumlah']} unit | {format_jam_per_unit(row['Jam per Unit'], row['Jumlah'])} | "
            f"{row['Hari/Bulan']} hari/bulan | {row['Konsumsi (kWh/Bulan)']} kWh/bulan"
        )

summary.append("")
summary.append("Saran penghematan:")
for s in build_suggestions(df_selected, ike):
    summary.append(f"- {s}")

pdf_bytes = buat_pdf_ringkasan(
    df_selected,
    luas_rumah,
    tarif_manual,
    total_kwh,
    total_biaya,
    ike,
    cat,
    build_suggestions(df_selected, ike),
)

st.download_button(
    "Unduh Hasil Simulasi (PDF)",
    data=pdf_bytes,
    file_name="hasil_simulasi_penggunaan_listrik.pdf",
    mime="application/pdf",
    use_container_width=True
)

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# ARAHAN SELESAI SIMULASI
# =========================================================
st.markdown('<div class="section">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Selesai simulasi?</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-caption">Tutup tab simulasi ini atau klik tab media interaktif yang masih terbuka di browser.</div>',
    unsafe_allow_html=True
)
st.markdown('</div>', unsafe_allow_html=True)

st.caption(
    "Catatan: Daya alat pada database merupakan estimasi untuk simulasi edukatif. "
    "Pengguna dapat memakai mode custom jika mengetahui watt aktual dari label alat. "
    "Jika alat tidak tersedia pada database, gunakan fitur Input alat manual."
)
