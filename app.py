import streamlit as st
import pandas as pd
# Tambahkan fungsi ini di awal file
def set_aesthetic_theme():
    st.markdown("""
        <style>
        /* Mengubah font agar lebih cantik */
        @import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;600&display=swap');
        html, body, [class*="css"] {
            font-family: 'Quicksand', sans-serif;
        }
        /* Membuat tampilan lebih soft dengan sudut melengkung */
        .stButton>button {
            border-radius: 20px;
            background-color: #FFC0CB; /* Pink Pastel */
            color: white;
            border: none;
        }
        .stDataFrame {
            border-radius: 15px;
        }
        /* Custom alert box */
        div.stError {
            border-radius: 15px;
            background-color: #FFE4E1;
            color: #D32F2F;
        }
        div.stSuccess {
            border-radius: 15px;
            background-color: #E8F5E9;
            color: #2E7D32;
        }
        </style>
    """, unsafe_allow_html=True)

# Panggil fungsi ini tepat setelah st.title
set_aesthetic_theme()
# 1. Inisialisasi Data (Bisa dihubungkan ke database/CSV nanti)
if 'inventory' not in st.session_state:
    data = [
        {"Name": "Beras", "Stock": 5.0, "Threshold": 2.0, "Unit": "kg"},
        {"Name": "Minyak Goreng", "Stock": 0.5, "Threshold": 1.0, "Unit": "Liter"},
        {"Name": "Sabun Mandi", "Stock": 1, "Threshold": 2, "Unit": "Batang"},
        {"Name": "Mie Instan", "Stock": 10, "Threshold": 5, "Unit": "Bungkus"}
    ]
    st.session_state.inventory = pd.DataFrame(data)

st.title("🏠 Inventory Tracker ✨")

# 2. Fitur Edit Data (Tabel Interaktif)
st.subheader("Edit Stok Barang")
edited_df = st.data_editor(st.session_state.inventory, use_container_width=True)
st.session_state.inventory = edited_df

# 3. Logika Pengecekan & Notifikasi (Alert System)
st.subheader("⚠️ Status Kebutuhan")

# Membuat kolom status
df = st.session_state.inventory
needs_restock = df[df['Stock'] <= df['Threshold']]

if not needs_restock.empty:
    for index, row in needs_restock.iterrows():
        st.error(f"⚠️ Segera Beli: **{row['Name']}** (Stok tersisa: {row['Stock']} {row['Unit']})")
else:
    st.success("✅ Semua stok aman!")

# 4. Tambah Barang Baru
with st.expander("➕ Tambah Barang Baru"):
    with st.form("add_item"):
        new_name = st.text_input("Nama Barang")
        new_stock = st.number_input("Stok Awal", min_value=0.0)
        new_threshold = st.number_input("Batas Minimum", min_value=0.0)
        new_unit = st.text_input("Satuan (kg/liter/pcs)")
        submitted = st.form_submit_button("Tambah")
        
        if submitted:
            new_row = {"Name": new_name, "Stock": new_stock, "Threshold": new_threshold, "Unit": new_unit}
            st.session_state.inventory = pd.concat([st.session_state.inventory, pd.DataFrame([new_row])], ignore_index=True)
            st.rerun()