import streamlit as st

st.set_page_config(page_title="9. Sınıf Ortalama Hesaplama", page_icon="🎓")

st.title("🎓 9. Sınıf MEB Ortalama Hesaplama")
st.write("Ders notlarını gir ve dönem sonu ortalaman ile belge durumunu anında öğren!")

dersler = {
    "Almanca": 2,
    "Beden Eğitimi": 2,
    "Biyoloji": 2,
    "Hayat Bilgisi / Adab-ı Muaşeret": 1,
    "Sağlık Bilgisi": 1,
    "Coğrafya": 2,
    "Fizik": 2,
    "Müzik": 2,
    "İngilizce": 6,
    "Kimya": 2,
    "Matematik": 6,
    "Tarih": 2,
    "Türk Dili ve Edebiyatı": 5,
    "Bilişim Teknolojileri": 1,
    "Din Kültürü": 2,
    "Siyer": 1
}

notlar = {}

# Dersleri iki sütun halinde şık kutucuklar olarak gösterelim
col1, col2 = st.columns(2)
ders_listesi = list(dersler.items())

for i, (ders, saat) in enumerate(ders_listesi):
    hedef_sutun = col1 if i % 2 == 0 else col2
    with hedef_sutun:
        notlar[ders] = st.number_input(
            f"{ders} ({saat} saat)", 
            min_value=0.0, 
            max_value=100.0, 
            value=0.0, 
            step=0.5
        )

if st.button("📊 Ortalamamı Hesapla", type="primary", use_container_width=True):
    toplam_agirlikli_puan = 0.0
    toplam_saat = sum(dersler.values())
    zayif_ders_sayisi = 0
    edebiyat_puani = notlar["Türk Dili ve Edebiyatı"]

    for ders, saat in dersler.items():
        puan = notlar[ders]
        toplam_agirlikli_puan += puan * saat
        if puan < 50:
            zayif_ders_sayisi += 1

    donem_ortalamasi = toplam_agirlikli_puan / toplam_saat

    st.divider()
    st.subheader(f"Dönem Sonu Ortalaman: {donem_ortalamasi:.4f}")
    st.write(f"**Toplam Ağırlıklı Puan:** {toplam_agirlikli_puan:.2f} / **Zayıf Ders:** {zayif_ders_sayisi} adet")

    if zayif_ders_sayisi > 0:
        st.warning("Zayıf dersin (50 altı) olduğu için belge alamıyorsun.")
    elif donem_ortalamasi >= 85.00:
        st.success("🎉 TEBRİKLER! Takdir Belgesi almaya hak kazandın!")
        st.balloons()
    elif donem_ortalamasi >= 70.00:
        st.success("👏 TEBRİKLER! Teşekkür Belgesi almaya hak kazandın!")
    else:
        st.info("Ortalaman 70.00 altında olduğu için belge alamıyorsun.")

    if donem_ortalamasi >= 50.00 and edebiyat_puani >= 70.00 and zayif_ders_sayisi <= 3:
        st.write("✅ **Sınıf Geçme:** Doğrudan sınıf geçme şartlarını sağlıyorsun.")
    else:
        st.error("⚠️ **Sınıf Geçme Uyarısı:** Edebiyat 70 barajı veya zayıf ders sayısı nedeniyle sorumlu geçme/kalma riski var.")
