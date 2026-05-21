# logic.py

class TreeNode:
    def __init__(self, name, node_type="Kategori", data=None):
        self.name = name
        self.node_type = node_type  # 'Root', 'Kategori', atau 'Produk'
        self.data = data or {}      # Menyimpan atribut tambahan (misal: harga, stok)
        self.children = []          # List anak (General Tree / N-ary)

    def add_child(self, child_node):
        self.children.append(child_node)

class GeneralTree:
    def __init__(self, root_name):
        self.root = TreeNode(root_name, node_type="Root")

    def find_node(self, current_node, name):
        """Pencarian rekursif (Depth-First Search) untuk menemukan node berdasarkan nama"""
        if current_node.name == name:
            return current_node
        
        for child in current_node.children:
            found = self.find_node(child, name)
            if found:
                return found
        return None

    def insert_node(self, parent_name, new_node):
        """Menyisipkan node baru di bawah parent yang ditentukan"""
        parent = self.find_node(self.root, parent_name)
        if parent:
            parent.add_child(new_node)
            return True
        return False

    def get_all_categories(self, current_node, categories_list=None):
        """Mengumpulkan semua nama node yang berjenis Root atau Kategori"""
        if categories_list is None:
            categories_list = []
            
        if current_node.node_type in ["Root", "Kategori"]:
            categories_list.append(current_node.name)
            for child in current_node.children:
                self.get_all_categories(child, categories_list)
                
        return categories_list