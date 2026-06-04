import qrcode
data = input("Enter the data to be encoded in the QR code: ")
img = qrcode.make(data)
img.save("qrcode.png")
print("QR code generated and saved as qrcode.png")
