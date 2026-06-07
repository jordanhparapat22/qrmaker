import qrcode

link = "inputyourlinkinhere.com"

# 1. Membuat QR Code secara instan dari link
x = qrcode.make(link)

# 2. FIX: Menghapus tanda '=' agar fungsi save berjalan dengan benar
x.save("link.png")

print("Sukses! QR Code link GitHub kamu sudah disimpan dengan nama 'link.png'")