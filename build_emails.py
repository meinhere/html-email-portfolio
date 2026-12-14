#!/usr/bin/env python3
"""Build 3 portfolio HTML emails: table layout, inline CSS, MSO ghost tables,
bulletproof VML buttons, dark-mode support, hidden preheaders, plain-text parts."""
import os

OUT = os.path.join(os.path.dirname(__file__), "emails")
os.makedirs(OUT, exist_ok=True)

HEAD = """<!DOCTYPE html>
<html lang="id" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<title>{title}</title>
<!--[if mso]><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml><![endif]-->
<style>
  html,body{{margin:0!important;padding:0!important;height:100%!important;width:100%!important}}
  *{{-ms-text-size-adjust:100%;-webkit-text-size-adjust:100%}}
  table,td{{mso-table-lspace:0pt!important;mso-table-rspace:0pt!important;border-collapse:collapse!important}}
  img{{-ms-interpolation-mode:bicubic;border:0;height:auto;line-height:100%;outline:none;text-decoration:none}}
  a{{text-decoration:none}}
  @media only screen and (max-width:620px){{
    .email-container{{width:100%!important;max-width:100%!important}}
    .stack{{display:block!important;width:100%!important;max-width:100%!important}}
    .stack-pad{{padding-left:0!important;padding-right:0!important}}
    .mobile-pad{{padding-left:20px!important;padding-right:20px!important}}
    .h1{{font-size:26px!important;line-height:32px!important}}
  }}
  @media (prefers-color-scheme: dark){{
    .dm-bg{{background-color:#14181d!important}}
    .dm-card{{background-color:#1e242c!important}}
    .dm-text{{color:#e8ecf1!important}}
    .dm-muted{{color:#a7b0bc!important}}
    .dm-border{{border-color:#333c47!important}}
  }}
  [data-ogsc] .dm-text{{color:#e8ecf1!important}}
  [data-ogsb] .dm-card{{background-color:#1e242c!important}}
</style>
</head>
<body class="dm-bg" style="margin:0;padding:0;word-spacing:normal;background-color:#eef1f4">
<div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all">{preheader}&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;</div>
<center role="article" aria-roledescription="email" lang="id" style="width:100%;background-color:#eef1f4" class="dm-bg">
<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0"><tr><td><![endif]-->
<table role="presentation" class="email-container" width="600" align="center" cellpadding="0" cellspacing="0" style="width:600px;max-width:600px;margin:0 auto">
{body}
</table>
<!--[if mso]></td></tr></table><![endif]-->
</center>
</body>
</html>
"""

def button(href, label, bg="#1e4d2e", fg="#ffffff"):
    return f"""<table role="presentation" cellpadding="0" cellspacing="0" align="center" style="margin:0 auto"><tr><td align="center">
<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" href="{href}" style="width:260px;height:48px;v-text-anchor:middle" arcsize="12%" fillcolor="{bg}" strokecolor="{bg}"><v:textbox inset="0,0,0,0"><center style="font-family:Arial,Helvetica,sans-serif;font-size:16px;font-weight:bold;color:{fg}">{label}</center></v:textbox></v:roundrect><![endif]-->
<!--[if !mso]><!--><a href="{href}" target="_blank" style="display:inline-block;background-color:{bg};color:{fg};font-family:Arial,Helvetica,sans-serif;font-size:16px;font-weight:bold;line-height:48px;text-align:center;width:260px;border-radius:6px">{label}</a><!--<![endif]-->
</td></tr></table>"""

FONT = "font-family:Arial,Helvetica,sans-serif"

# ---------- 1. Transactional: booking confirmation ----------
body1 = f"""
<tr><td style="padding:28px 0 16px 0;text-align:center">
  <span class="dm-text" style="{FONT};font-size:22px;font-weight:bold;letter-spacing:2px;color:#10301f">ARENAKU</span>
  <span style="{FONT};font-size:12px;letter-spacing:3px;color:#6b7a6e"> FUTSAL</span>
</td></tr>
<tr><td class="dm-card" style="background-color:#ffffff;border-radius:10px;padding:36px 40px" >
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
    <tr><td class="mobile-pad" style="padding:0">
      <h1 class="h1 dm-text" style="margin:0 0 10px 0;{FONT};font-size:28px;line-height:34px;color:#10301f">Booking kamu terkonfirmasi</h1>
      <p class="dm-muted" style="margin:0 0 24px 0;{FONT};font-size:15px;line-height:22px;color:#4a5560">Halo <strong class="dm-text" style="color:#10301f">Budi Santoso</strong>, slot lapanganmu sudah kami kunci. Tunjukkan kode booking ini saat tiba di venue.</p>
    </td></tr>
    <tr><td style="background-color:#10301f;border-radius:8px;padding:18px;text-align:center">
      <div style="{FONT};font-size:11px;letter-spacing:2px;color:#b9d6c0">KODE BOOKING</div>
      <div style="{FONT};font-size:26px;font-weight:bold;letter-spacing:2px;color:#c8f04b;padding-top:4px">ARK-20261220-K7PX2M9Q</div>
    </td></tr>
    <tr><td style="padding-top:24px">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
        <tr><td class="dm-muted" style="{FONT};font-size:13px;color:#6b7a6e;padding:8px 0;border-bottom:1px solid #e3e8e4" >Lapangan</td><td class="dm-text" align="right" style="{FONT};font-size:14px;font-weight:bold;color:#10301f;padding:8px 0;border-bottom:1px solid #e3e8e4">Lapangan A — Rumput Sintetis</td></tr>
        <tr><td class="dm-muted" style="{FONT};font-size:13px;color:#6b7a6e;padding:8px 0;border-bottom:1px solid #e3e8e4">Tanggal</td><td class="dm-text" align="right" style="{FONT};font-size:14px;font-weight:bold;color:#10301f;padding:8px 0;border-bottom:1px solid #e3e8e4">Minggu, 20 Desember 2026</td></tr>
        <tr><td class="dm-muted" style="{FONT};font-size:13px;color:#6b7a6e;padding:8px 0;border-bottom:1px solid #e3e8e4">Jam</td><td class="dm-text" align="right" style="{FONT};font-size:14px;font-weight:bold;color:#10301f;padding:8px 0;border-bottom:1px solid #e3e8e4">19.00 – 21.00 WIB (2 jam)</td></tr>
        <tr><td class="dm-muted" style="{FONT};font-size:13px;color:#6b7a6e;padding:8px 0;border-bottom:1px solid #e3e8e4">Total</td><td class="dm-text" align="right" style="{FONT};font-size:14px;font-weight:bold;color:#10301f;padding:8px 0;border-bottom:1px solid #e3e8e4">Rp290.000</td></tr>
        <tr><td class="dm-muted" style="{FONT};font-size:13px;color:#6b7a6e;padding:8px 0;border-bottom:1px solid #e3e8e4">DP diterima</td><td align="right" style="{FONT};font-size:14px;font-weight:bold;color:#1e7d3a;padding:8px 0;border-bottom:1px solid #e3e8e4">Rp87.000</td></tr>
        <tr><td class="dm-muted" style="{FONT};font-size:13px;color:#6b7a6e;padding:8px 0">Sisa bayar di venue</td><td class="dm-text" align="right" style="{FONT};font-size:16px;font-weight:bold;color:#10301f;padding:8px 0">Rp203.000</td></tr>
      </table>
    </td></tr>
    <tr><td style="padding-top:28px">{button("https://arenaku-ivory.vercel.app", "Lihat Detail Booking")}</td></tr>
    <tr><td style="padding-top:20px"><p class="dm-muted" style="margin:0;{FONT};font-size:13px;line-height:19px;color:#6b7a6e">Butuh reschedule? Balas email ini atau hubungi admin via WhatsApp maksimal 6 jam sebelum jam main. DP tidak dapat dikembalikan untuk pembatalan kurang dari 6 jam.</p></td></tr>
  </table>
</td></tr>
<tr><td style="padding:20px 40px;text-align:center"><p class="dm-muted" style="margin:0;{FONT};font-size:12px;line-height:17px;color:#8a968d">ArenaKu Futsal · Jl. Contoh No. 1, Nganjuk<br>Email transaksional — kamu menerima ini karena melakukan booking di ArenaKu.</p></td></tr>
"""

txt1 = """ARENAKU FUTSAL — Booking Terkonfirmasi

Halo Budi Santoso, slot lapanganmu sudah kami kunci.
Kode booking: ARK-20261220-K7PX2M9Q

Lapangan: Lapangan A — Rumput Sintetis
Tanggal: Minggu, 20 Desember 2026
Jam: 19.00–21.00 WIB (2 jam)
Total: Rp290.000 | DP diterima: Rp87.000 | Sisa: Rp203.000

Detail booking: https://arenaku-ivory.vercel.app
Reschedule maksimal 6 jam sebelum jam main.
"""

# ---------- 2. Promo: two-column laundry offers ----------
def promo_card(title, price, old, desc, bg):
    return f"""<table role="presentation" width="100%" cellpadding="0" cellspacing="0" class="dm-card" style="background-color:#ffffff;border-radius:10px">
<tr><td style="background-color:{bg};border-radius:10px 10px 0 0;padding:22px 20px;text-align:center">
<div style="{FONT};font-size:17px;font-weight:bold;color:#ffffff">{title}</div>
<div style="{FONT};font-size:12px;color:#d8e6f5;padding-top:4px"><s>{old}</s></div>
<div style="{FONT};font-size:26px;font-weight:bold;color:#ffffff;padding-top:2px">{price}</div>
<div style="{FONT};font-size:12px;color:#d8e6f5">per kg</div></td></tr>
<tr><td style="padding:16px 20px 20px 20px"><p class="dm-muted" style="margin:0;{FONT};font-size:13px;line-height:19px;color:#4a5560;text-align:center">{desc}</p></td></tr></table>"""

body2 = f"""
<tr><td style="padding:28px 0 6px 0;text-align:center">
  <span class="dm-text" style="{FONT};font-size:22px;font-weight:bold;letter-spacing:1px;color:#0d3b66">LaundryKu</span>
</td></tr>
<tr><td style="padding:0 0 18px 0;text-align:center"><span class="dm-muted" style="{FONT};font-size:12px;letter-spacing:2px;color:#6b7a8d">CUCI BERSIH · ANTAR JEMPUT · LACAK STATUS</span></td></tr>
<tr><td style="background-color:#0d3b66;border-radius:12px;padding:34px 36px;text-align:center">
  <div style="{FONT};font-size:12px;letter-spacing:3px;color:#9fc7ee">PROMO AKHIR TAHUN</div>
  <h1 class="h1" style="margin:10px 0 8px 0;{FONT};font-size:32px;line-height:38px;color:#ffffff">Diskon 30% Semua Paket</h1>
  <p style="margin:0;{FONT};font-size:15px;line-height:22px;color:#d8e6f5">Berlaku 15–31 Desember 2026 di semua outlet. Antar-jemput gratis radius 3 km.</p>
</td></tr>
<tr><td style="padding:20px 0 0 0">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
    <td class="stack" width="290" valign="top" style="padding-right:10px">{promo_card("Cuci Kilat 6 Jam", "Rp10.500", "Rp15.000", "Cuci, kering, setrika, lipat rapi. Selesai di hari yang sama, cocok untuk kebutuhan mendadak.", "#14608f")}</td>
    <td class="stack" width="290" valign="top" style="padding-left:10px">{promo_card("Setrika Saja", "Rp5.600", "Rp8.000", "Sudah cuci di rumah? Kami setrika dan lipat sampai licin, wangi tahan lama, siap pakai.", "#1a7a5c")}</td>
  </tr></table>
</td></tr>
<tr><td class="dm-card" style="background-color:#ffffff;border-radius:10px;padding:24px 32px;margin-top:20px">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
    <tr><td style="padding-top:4px"><p class="dm-text" style="margin:0 0 6px 0;{FONT};font-size:16px;font-weight:bold;color:#0d3b66;text-align:center">Lacak cucianmu tanpa chat admin</p>
    <p class="dm-muted" style="margin:0 0 18px 0;{FONT};font-size:13px;line-height:19px;color:#4a5560;text-align:center">Masukkan kode di nota untuk melihat status: Diterima → Dicuci → Dikeringkan → Setrika &amp; Lipat → Siap Diambil.</p></td></tr>
    <tr><td>{button("https://laundryku-five.vercel.app", "Lacak Cucian Saya", bg="#0d3b66")}</td></tr>
  </table>
</td></tr>
<tr><td style="padding:20px 40px;text-align:center"><p class="dm-muted" style="margin:0;{FONT};font-size:12px;line-height:17px;color:#8a968d">LaundryKu · 3 outlet di Nganjuk · Buka 07.00–20.00 WIB<br><a href="#" style="color:#6b7a8d;text-decoration:underline">Berhenti berlangganan</a> · <a href="#" style="color:#6b7a8d;text-decoration:underline">Lihat versi web</a></p></td></tr>
"""

txt2 = """LaundryKu — Promo Akhir Tahun: Diskon 30% Semua Paket
Berlaku 15–31 Desember 2026. Antar-jemput gratis radius 3 km.

Cuci Kilat 6 Jam: Rp10.500/kg (normal Rp15.000)
Setrika Saja: Rp5.600/kg (normal Rp8.000)

Lacak cucian: https://laundryku-five.vercel.app
Berhenti berlangganan: [tautan unsubscribe]
"""

# ---------- 3. Newsletter ----------
def article(tag, title, desc, href="#"):
    return f"""<tr><td style="padding:18px 0;border-bottom:1px solid #e3e8e4">
<div style="{FONT};font-size:11px;font-weight:bold;letter-spacing:2px;color:#b3541e">{tag}</div>
<h2 class="dm-text" style="margin:6px 0 6px 0;{FONT};font-size:19px;line-height:25px;color:#1c2430">{title}</h2>
<p class="dm-muted" style="margin:0 0 8px 0;{FONT};font-size:14px;line-height:21px;color:#4a5560">{desc}</p>
<a href="{href}" style="{FONT};font-size:13px;font-weight:bold;color:#0d3b66">Baca selengkapnya &rarr;</a></td></tr>"""

body3 = f"""
<tr><td style="padding:28px 0 14px 0">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
    <td><span class="dm-text" style="{FONT};font-size:24px;font-weight:bold;color:#1c2430">Tech Digest</span></td>
    <td align="right"><span class="dm-muted" style="{FONT};font-size:12px;color:#6b7a8d">Edisi Desember 2026</span></td>
  </tr></table>
</td></tr>
<tr><td style="background-color:#1c2430;border-radius:12px;padding:32px 36px">
  <div style="{FONT};font-size:11px;letter-spacing:3px;color:#e9a13b">ARTIKEL UTAMA</div>
  <h1 class="h1" style="margin:10px 0 8px 0;{FONT};font-size:28px;line-height:35px;color:#ffffff">Kenapa HTML Email Masih Pakai Tabel di 2026</h1>
  <p style="margin:0 0 18px 0;{FONT};font-size:15px;line-height:22px;color:#c4cdd8">Flexbox dan grid gagal di Outlook klasik yang memakai mesin render Microsoft Word. Ini cara developer email membangun layout yang tetap rapi di Gmail, Apple Mail, dan Outlook sekaligus.</p>
  <a href="#" style="display:inline-block;background-color:#e9a13b;color:#1c2430;{FONT};font-size:14px;font-weight:bold;line-height:42px;padding:0 24px;border-radius:6px">Baca Artikel</a>
</td></tr>
<tr><td class="dm-card" style="background-color:#ffffff;border-radius:12px;padding:10px 36px 22px 36px">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
    {article("TUTORIAL", "Bulletproof Button: Tombol yang Tidak Pecah di Outlook", "Padding pada tautan diabaikan Outlook. Solusinya: tombol berbasis tabel untuk semua klien, plus VML roundrect khusus Outlook lewat conditional comment MSO.")}
    {article("QA & TESTING", "Checklist Sebelum Kirim: 9 Tes yang Menyelamatkan Kampanye", "Ukuran HTML di bawah 102 KB agar tidak terpotong Gmail, alt text di semua gambar, preheader tersembunyi, mode gelap, dan versi teks polos — urutan tes 10 menit sebelum tombol kirim ditekan.")}
    {article("DELIVERABILITY", "SPF, DKIM, DMARC dalam Bahasa Sederhana", "Tiga catatan DNS yang menentukan apakah emailmu masuk inbox atau folder spam, dan cara memeriksanya tanpa alat berbayar.")}
  </table>
</td></tr>
<tr><td style="padding:22px 40px;text-align:center">
  <p class="dm-muted" style="margin:0 0 6px 0;{FONT};font-size:12px;line-height:17px;color:#8a968d">Tech Digest · Jl. Contoh No. 2, Jakarta · Dikirim sebulan sekali, tanpa spam.</p>
  <p style="margin:0;{FONT};font-size:12px"><a href="#" style="color:#6b7a8d;text-decoration:underline">Atur preferensi</a> · <a href="#" style="color:#6b7a8d;text-decoration:underline">Berhenti berlangganan</a> · <a href="#" style="color:#6b7a8d;text-decoration:underline">Arsip edisi</a></p>
</td></tr>
"""

txt3 = """Tech Digest — Edisi Desember 2026

ARTIKEL UTAMA: Kenapa HTML Email Masih Pakai Tabel di 2026
Flexbox dan grid gagal di Outlook klasik (mesin render Word).

- Tutorial: Bulletproof Button untuk Outlook (VML + conditional MSO)
- QA: Checklist 9 tes sebelum kirim (ukuran <102 KB, alt text, preheader, dark mode, plain text)
- Deliverability: SPF, DKIM, DMARC dalam bahasa sederhana

Atur preferensi / berhenti berlangganan: [tautan]
"""

files = [
    ("01-transactional-booking.html", "Konfirmasi Booking — ArenaKu", "Booking terkonfirmasi: Lapangan A, Minggu 20 Des 19.00 WIB. Kode ARK-20261220-K7PX2M9Q", body1, txt1),
    ("02-promo-laundry.html", "Promo Akhir Tahun — LaundryKu", "Diskon 30% semua paket cuci + antar-jemput gratis sampai 31 Desember", body2, txt2),
    ("03-newsletter-techdigest.html", "Tech Digest — Edisi Desember 2026", "Kenapa HTML email masih pakai tabel, bulletproof button, dan checklist QA sebelum kirim", body3, txt3),
]

for name, title, pre, body, txt in files:
    html = HEAD.format(title=title, preheader=pre, body=body)
    with open(os.path.join(OUT, name), "w") as f:
        f.write(html)
    with open(os.path.join(OUT, name.replace(".html", ".txt")), "w") as f:
        f.write(txt)
    print(name, len(html.encode()), "bytes")
