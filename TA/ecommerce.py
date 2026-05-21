# ecommerce.py
from logic import TreeNode, GeneralTree

class EcommerceCatalog(GeneralTree):
    def __init__(self, store_name):
        super().__init__(store_name)

    def add_category(self, parent_name, category_name):
        """Menambahkan Kategori baru. Validasi: Parent tidak boleh berupa Produk."""
        parent_node = self.find_node(self.root, parent_name)
        if not parent_node:
            raise ValueError(f"Induk '{parent_name}' tidak ditemukan.")
        if parent_node.node_type == "Produk":
            raise ValueError("Produk tidak bisa memiliki sub-kategori!")
            
        # Periksa duplikasi nama untuk mencegah siklus atau kebingungan visual
        if self.find_node(self.root, category_name):
            raise ValueError(f"Nama '{category_name}' sudah ada di katalog.")
            
        new_category = TreeNode(category_name, node_type="Kategori")
        self.insert_node(parent_name, new_category)
        return True

    def add_product(self, category_name, product_name, price, stock):
        """Menambahkan Produk beserta data meta (harga, stok)."""
        parent_node = self.find_node(self.root, category_name)
        if not parent_node:
            raise ValueError(f"Kategori '{category_name}' tidak ditemukan.")
        if parent_node.node_type == "Produk":
            raise ValueError("Tidak dapat menambahkan produk ke dalam produk lain!")
            
        if self.find_node(self.root, product_name):
            raise ValueError(f"Produk '{product_name}' sudah ada.")
            
        product_data = {"harga": price, "stok": stock}
        new_product = TreeNode(product_name, node_type="Produk", data=product_data)
        self.insert_node(category_name, new_product)
        return True