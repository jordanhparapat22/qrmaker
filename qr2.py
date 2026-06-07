import qrcode

def generator(teks):
    # Membuat objek QR Code di dalam fungsi agar selalu bersih (Clean Code)
    qr = qrcode.QRCode(
        version=1, 
        box_size=10, 
        border=5
    )
    
    # 1. Tambahkan data teks
    qr.add_data(teks)
    qr.make(fit=True)
    
    # 2. Fix nama file (ditambahkan titik sebelum png)
    name_img = "qrcode_" + str(teks) + ".png"
    
    # 3. Generate dan simpan gambar
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(name_img)
    print(f"Sukses! QR Code disimpan dengan nama: {name_img}")

# Menjalankan fungsi
generator("jrdn")