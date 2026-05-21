# app.py
import streamlit as st
import graphviz
from ecommerce import EcommerceCatalog

# 1. Inisialisasi State E-Commerce
if 'catalog' not in st.session_state:
    catalog = EcommerceCatalog("TokoPusat")
    # Data Awal (Seeding)
    catalog.add_category("TokoPusat", "Elektronik")
    catalog.add_category("TokoPusat", "Pakaian")
    catalog.add_product("Elektronik", "Laptop Asus", 15000000, 10)
    catalog.add_product("Elektronik", "Smartphone", 5000000, 25)
    catalog.add_category("Pakaian", "Pria")
    catalog.add_product("Pria", "Kemeja Flanel", 150000, 50)
    st.session_state.catalog = catalog

fs = st.session_state.catalog

# 2. Fungsi Rendering Rekursif Graphviz
def render_graph(node, graph):
    # Penentuan bentuk dan warna berdasarkan node_type
    if node.node_type == "Root":
        graph.node(node.name, node.name, shape="house", style="filled", fillcolor="#ffb6c1", fontname="Helvetica")
    elif node.node_type == "Kategori":
        graph.node(node.name, node.name, shape="folder", style="filled", fillcolor="#ffd700", fontname="Helvetica")
    elif node.node_type == "Produk":
        # Menampilkan detail data produk di dalam graf
        harga = f"Rp {node.data['harga']:,}"
        label = f"{node.name}\n{harga}\nStok: {node.data['stok']}"
        graph.node(node.name, label, shape="note", style="filled", fillcolor="#98fb98", fontname="Helvetica")

    # Rekursi untuk anak-anaknya dan pembuatan edge (garis penghubung)
    for child in node.children:
        render_graph(child, graph)
        graph.edge(node.name, child.name)

# 3. Antarmuka Pengguna (UI)
st.set_page_config(layout="wide")
st.title("🛒 E-Commerce Catalog Manager (Tree Data Structure)")

col1, col2 = st.columns([1, 2])

with col1:
    st.header("Manajemen Katalog")
    
    # Mengambil list kategori aktif secara dinamis dari pohon
    available_categories = fs.get_all_categories(fs.root)
    
    # Form Tambah Kategori
    with st.expander("📁 Tambah Kategori Baru", expanded=True):
        parent_cat = st.selectbox("Pilih Induk Kategori:", available_categories, key="sel_cat")
        new_cat_name = st.text_input("Nama Kategori Baru:")
        if st.button("Tambah Kategori"):
            if new_cat_name:
                try:
                    fs.add_category(parent_cat, new_cat_name)
                    st.success(f"Kategori '{new_cat_name}' berhasil ditambahkan!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))
            else:
                st.warning("Nama kategori tidak boleh kosong.")

    # Form Tambah Produk
    with st.expander("📦 Tambah Produk Baru", expanded=True):
        parent_prod = st.selectbox("Masukkan ke Kategori:", available_categories, key="sel_prod")
        new_prod_name = st.text_input("Nama Produk:")
        prod_price = st.number_input("Harga (Rp):", min_value=0, step=1000)
        prod_stock = st.number_input("Stok:", min_value=0, step=1)
        
        if st.button("Tambah Produk"):
            if new_prod_name:
                try:
                    fs.add_product(parent_prod, new_prod_name, int(prod_price), int(prod_stock))
                    st.success(f"Produk '{new_prod_name}' berhasil ditambahkan!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))
            else:
                st.warning("Nama produk tidak boleh kosong.")

with col2:
    st.header("Visualisasi Hierarki")
    # Inisialisasi Digraph
    dot = graphviz.Digraph(engine="dot")
    dot.attr(rankdir='TB') # Top to Bottom
    
    # Bangun graf mulai dari root
    render_graph(fs.root, dot)
    
    # Tampilkan di Streamlit
    st.graphviz_chart(dot, use_container_width=True)