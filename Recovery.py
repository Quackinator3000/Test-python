import os

# Define source and destination
bin_file = r"D:\Recovered_Images\Raw_usb.bin"
output_folder = r"D:\Recovered_Images\recovered"

# Ensure output directory exists
os.makedirs(output_folder, exist_ok=True)

# JPEG header & footer signatures
jpg_header = b'\xff\xd8'
jpg_footer = b'\xff\xd9'

try:
    with open(bin_file, 'rb') as file:
        data = file.read()

    jpg_count = 0
    pos = 0

    while pos < len(data):
        start = data.find(jpg_header, pos)  # Find JPEG header
        if start == -1:
            break

        end = data.find(jpg_footer, start)  # Find JPEG footer
        if end == -1:
            break

        jpg_data = data[start:end+2]  # Extract full JPEG data
        jpg_filename = os.path.join(output_folder, f"recovered_{jpg_count}.jpg")

        with open(jpg_filename, 'wb') as jpg_file:
            jpg_file.write(jpg_data)

        print(f"Recovered: {jpg_filename}")
        jpg_count += 1
        pos = end + 2  # Move position past current image

    print(f"Recovery complete! {jpg_count} images extracted.")
except Exception as e:
    print(f"Error: {e}")