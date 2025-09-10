# Mã hóa thay thế bằng phép toán cộng với k = STT = 35 theo danh sách. 
# Plaintext là P = TenCuaBan = HoangThiMinhNgoc. Thep Z26.
# Như hình thức 4.1. Làm trên Github. Ghi link vào word và nộp vào đây.

def thaythe_cong(text, key, alphabet):
    encrypted = ""
    text = text.upper() 

    for char in text:
        if char in alphabet:
            P = alphabet.index(char) # C = (P + key) mod 26
            C = (P + key) % 26
            encrypted += alphabet[C]
        else:
            encrypted += char
    return encrypted

plaintext = "Hoang Thi Minh Ngoc"
key = 35  # STT = 35
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

result = thaythe_cong(plaintext, key, alphabet)

print("Văn bản gốc  :", plaintext)
print("Mã hóa       :", result) 