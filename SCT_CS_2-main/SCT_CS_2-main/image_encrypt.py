from PIL import Image
import numpy as np
import random

def swap_pixels(arr, key):
    random.seed(key)
    flat = arr.reshape(-1, arr.shape[-1])
    idx = list(range(len(flat)))
    random.shuffle(idx)
    new_flat = flat[idx]
    return new_flat.reshape(arr.shape)

def reverse_swap_pixels(arr, key):
    random.seed(key)
    flat = arr.reshape(-1, arr.shape[-1])
    idx = list(range(len(flat)))
    random.shuffle(idx)
    reverse_idx = np.argsort(idx)
    new_flat = flat[reverse_idx]
    return new_flat.reshape(arr.shape)

def xor_pixels(arr, key):
    return arr ^ key

def encrypt_image(input_path, output_path, swap_key, xor_key):
    img = Image.open(input_path)
    arr = np.array(img)
    arr = swap_pixels(arr, swap_key)
    arr = xor_pixels(arr, xor_key)
    out_img = Image.fromarray(arr)
    out_img.save(output_path)
    print(f"Encryption complete: {output_path}")

def decrypt_image(input_path, output_path, swap_key, xor_key):
    img = Image.open(input_path)
    arr = np.array(img)
    arr = xor_pixels(arr, xor_key)
    arr = reverse_swap_pixels(arr, swap_key)
    out_img = Image.fromarray(arr)
    out_img.save(output_path)
    print(f"Decryption complete: {output_path}")

def main():
    print("Image Encryption & Decryption Tool")
    mode = input("Enter mode ('encrypt' or 'decrypt'): ").strip().lower()
    input_path = input("Enter path to input image: ").strip()
    output_path = input("Enter path to save output image: ").strip()
    swap_key = int(input("Enter numeric key for pixel swapping: ").strip())
    xor_key = int(input("Enter numeric key for XOR operation (0-255): ").strip())

    if mode == 'encrypt':
        encrypt_image(input_path, output_path, swap_key, xor_key)
    elif mode == 'decrypt':
        decrypt_image(input_path, output_path, swap_key, xor_key)
    else:
        print("Invalid mode selected. Please enter 'encrypt' or 'decrypt'.")

if __name__ == "__main__":
    main()
