import streamlit as st


# FUNGSI KONVERSI SUHU
def konversi_suhu(nilai, asal, tujuan):

    if asal == "Celsius":
        celsius = nilai
    elif asal == "Fahrenheit":
        celsius = (nilai - 32) * 5 / 9

    if tujuan == "Celsius":
        return celsius
    elif tujuan == "Fahrenheit":
        return (celsius * 9 / 5) + 32


# JUDUL APLIKASI
st.title("kalkulator suhu")
st.write("Aplikasi konversi suhu Celsius, Fahrenheit")

# INPUT DATA SUHU
nilai = st.number_input("masukkan nilai suhu:", value=0.0)

asal = st.selectbox("pilih satuan suhu asal:", ["Celsius", "Fahrenheit"])

tujuan = st.selectbox("konversi suhu ke:", ["Celsius", "Fahrenheit"])

# KONVERSI SUHU
if st.button("hitung suhu"):
    hasil = konversi_suhu(nilai, asal, tujuan)

    st.metric(
        "Hasil Konversi Suhu", f"{hasil:.2f} °{'C' if tujuan == 'Celsius' else 'F'}"
    )

    # UNTUK MENENTUKAN KONDISI
    if asal == "Celsius":
        suhu_celsius = nilai
    elif asal == "Fahrenheit":
        suhu_celsius = (nilai - 32) * 5 / 9

    if suhu_celsius < 15:
        st.info("Kondisi suhu: Sangat dingin")

    elif suhu_celsius < 20:
        st.success("Kondisi suhu: Sejuk")

    elif suhu_celsius < 30:
        st.success("Kondisi suhu: Hangat")

    elif suhu_celsius < 40:
        st.error("Kondisi suhu: Panas")
