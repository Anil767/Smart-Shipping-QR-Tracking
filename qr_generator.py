import qrcode

laptop_ip = "10.200.38.185"

url = f"http://{laptop_ip}:5000/container/CONT-1001"

qr = qrcode.make(url)

qr.save("FINAL_CONTAINER_QR.png")

print("QR Code Generated Successfully!")
print(url)