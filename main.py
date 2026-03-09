from book import Book

# Membuat object Book
book1 = Book("Python Programming", "John Doe", 100)
book2 = Book("Learn Java", "Jane Smith", 150)

# Menampilkan info buku
print(book1.get_info())
print(book2.get_info())

# Menerapkan diskon
book1.apply_discount(0.1)
book2.apply_discount(0.2)

print("\nSetelah diskon:")
print(book1.get_info())
print(book2.get_info())