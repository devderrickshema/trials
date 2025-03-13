import qrcode # type: ignore

# URL you want to generate a QR code for
url = "https://dopebox.watch/movies/"

# Create a QR code instance
qr = qrcode.QRCode(
    version=1,  # controls the size of the QR code (1 is the smallest)
    error_correction=qrcode.constants.ERROR_CORRECT_L,  # level of error correction
    box_size=10,  # size of each box in the QR code grid
    border=4,  # thickness of the border
)

# Add the URL to the QR code instance
qr.add_data(url)

qr.make(fit=True)

# Create an image from the QR code
img = qr.make_image(fill='black', back_color='white')

# Save the image to a file
img.save("movie_qr_code.png")

print("QR code has been generated and saved as 'movie_qr_code.png'")
