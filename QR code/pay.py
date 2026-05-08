import qrcode

url=input("Enter Text to  URL")

img = qrcode.make(url)

img.save("qrcode.png")          

print("QR Code generated and saved as qrcode.png")