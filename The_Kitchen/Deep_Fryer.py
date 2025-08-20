import hashlib
HEADER_SIZE = 24
def compute_hash(file_name, file_size):
    ascii_sum = sum(ord(char) for char in file_name)
    hash_input = int(file_size * ascii_sum)
    hash_key = hashlib.sha256(str(hash_input).encode()).digest()

    # Save the hash key to a text file
    with open("hash_key.txt", "wb") as f:
        f.write(hash_key)

    return hash_key

def xor_data(data, key):
    return bytes([data[i] ^ key[i % len(key)] for i in range(len(data))])

def process_image():
    file_path = input("Enter the path to the image file: ")

    try:
        with open(file_path, 'rb') as f:
            file_data = f.read()
    except FileNotFoundError:
        print("Error: File not found. Please provide a valid path.")
        return

    file_size = len(file_data)
    header = file_data[:HEADER_SIZE]
    body = file_data[HEADER_SIZE:len(file_data) + 1]

    half_size = file_size * 0.5
    block_a = body[:int(half_size)]
    block_b = body[int(half_size):]

    hash_key = compute_hash(file_path, file_size)

    block_c = xor_data(block_a, hash_key)
    block_d = xor_data(block_b, hash_key)

    # Ensure the header is correctly placed over block_c
    
    block_c[0:HEADER_SIZE] = header

    output_file = "output.jpg"
    result_data = block_c + block_d

    with open(output_file, "wb") as f_out:
        f_out.write(result_data)

    print(f"Processed image saved as '{output_file}'")
    print("Hash key saved as 'hash_key.txt'")

# Run the function
process_image()