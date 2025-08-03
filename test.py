import pandas as pd
import qrcode
from PIL import Image, ImageDraw, ImageFont
import os

# Load CSV
file_path = r'C:\Users\hasie\Downloads\checklist.csv'
df = pd.read_csv(file_path)

# Template and font paths
template_path = r'C:\Users\hasie\Downloads\pyp.jpeg'  # Your background image
font_path = r'C:\Windows\Fonts\arial.ttf'
output_folder = r'C:\Users\hasie\OneDrive\Desktop\Bar Codes\Tickets'

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

# Loop through top few for testing
for index, row in df.head().iterrows():
    name = row['full_name']
    barcode_id = str(row['barcode_id'])
    category = row['category']

    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=15,
        border=2,
    )
    qr.add_data(barcode_id)
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color='black', back_color='white').convert('RGB')
    qr_img = qr_img.resize((450, 450))

    # Open ticket template
    ticket = Image.open(template_path).convert('RGB')
    draw = ImageDraw.Draw(ticket)
    font = ImageFont.truetype(font_path, 28)  # Slightly larger font

    # Get dimensions
    ticket_width, ticket_height = ticket.size
    qr_width, qr_height = qr_img.size

    # Position QR bottom-center
    x = (ticket_width - qr_width) // 2
    y = ticket_height - qr_height - 70
    ticket.paste(qr_img, (x, y))

    # Save ticket
    safe_name = name.replace(' ', '_').replace('/', '_')
    out_path = os.path.join(output_folder, f"{safe_name}_ticket.png")
    ticket.save(out_path)

print("✅ E-tickets generated and saved to:", output_folder)
