import os

# Define paths
bin_file = r"D:\user files\usb_backup.bin"
output_folder = r"D:\Recovered_Images"

# Known image file headers
HEADERS = {
    "JPEG": b"\xFF\xD8\xFF",
    "CR2": b"\x49\x49\x2A\x00\x10",
    "TIFF": b"\x49\x49\x2A\x00"
}
FOOTERS = {
    "JPEG": b"\xFF\xD9",
    "CR2": b"\x00\x00\x00\x00",
    "TIFF": b"\x00\x00\x00\x00"
}

def extract_images():
    with open(bin_file, "rb") as file:
        data = file.read()

    for img_type, header in HEADERS.items():
        start = data.find(header)
        end = data.find(FOOTERS[img_type], start)

        if start != -1 and end != -1:
            extracted_data = data[start:end + len(FOOTERS[img_type])]
            output_filename = os.path.join(output_folder, f"Recovered_{img_type}.img")

            with open(output_filename, "wb") as new_file:
                new_file.write(extracted_data)

            print(f"Overwriting bad recoveries: {output_filename}")
        else:
            print(f"No {img_type} images found in `usb_backup.bin`.")

# Run recovery directly to `D:\Recovered_Images\`
extract_images()

print("Binary file scan & overwrite complete!")