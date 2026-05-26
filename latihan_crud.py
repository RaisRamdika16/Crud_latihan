Todo = []

def display_menu():
    print("\nMenu:")
    print("1. Lihat Todo")
    print("2. Tambah Todo")
    print("3. Hapus Todo")
    print("6. Exit")

def lihat_Todo():
    print("\nDaftar Todo:")

    if not Todo:
        print("Data kosong.")
        return

    for i, todo in enumerate(Todo, 1):
        print(f"{i}. {todo}")

def tambah_Todo():
    new_todo = input("Masukkan todo: ")
    Todo.append(new_todo)
    print("Data berhasil ditambahkan.")
    
def hapus_Todo():
    if not Todo:
        print("Data kosong, tidak ada yang bisa dihapus.")
        return

    lihat_Todo()

    nomor = int(input("Masukkan nomor todo yang mau dihapus: "))
    
    if 1 <= nomor <= len(Todo):
        hapus = Todo.pop(nomor - 1)
        print(f"Todo '{hapus}' berhasil dihapus.")
    else:
        print("Nomor tidak valid.")

def main():
    while True:
        display_menu()
        choice = input("Pilih menu (1-6): ")
        
        if choice == '1':
            lihat_Todo()
        elif choice == '2':
            tambah_Todo()
        elif choice == '3':
            hapus_Todo()
        elif choice == '6':
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")
            
# program berjalan mulai dari sini
if __name__ == "__main__":
    main()