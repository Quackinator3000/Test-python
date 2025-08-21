import os

# Define source and destination
source_drive = r'\\.\F:'  # Raw access to the SD card
destination_file = 'D:\\Recovered_images\\Raw_usb.bin'

# Set buffer size (adjust as needed)
buffer_size = 4 * 1024 * 1024  # 4MB

# Get SD card size (assuming 32GB)
total_size = 8 * 1024 * 1024 * 1024  # 32GB in bytes
copied = 0

try:
    with open(source_drive, 'rb') as src, open(destination_file, 'wb') as dest:
        while chunk := src.read(buffer_size):
            dest.write(chunk)
            copied += len(chunk)
            percent_done = (copied / total_size) * 100
            print(f"Progress: {percent_done:.2f}%")
    
    print("Recovery complete!")
except Exception as e:
    print(f"Error: {e}")