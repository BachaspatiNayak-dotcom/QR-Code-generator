import qrcode

data=input('enter text or URL:').strip()
filename=input('enter the filename:').strip()
qr=qrcode.QRCode(box_size=15,border=5)
qr.add_data(data)
img=qr.make_image(fill_color='black',back_color='white')
img.save(filename)
print(f'qr code saved as {filename}')