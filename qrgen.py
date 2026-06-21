import qrcode
from PIL import Image
import os

# -----------------------------
# BASIC QR GENERATION FUNCTION
# -----------------------------
def generate_qr(data, filename="qrcode.png", fill_color="black", back_color="white", box_size=10, border=4):
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=box_size,
            border=border
        )

        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(fill_color=fill_color, back_color=back_color)

        img.save(filename)

        print(f"[SUCCESS] QR Code saved as {filename}")

    except Exception as e:
        print(f"[ERROR] {e}")


# -----------------------------
# QR WITH LOGO (ADVANCED)
# -----------------------------
def generate_qr_with_logo(data, logo_path, filename="qr_with_logo.png"):
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4
        )

        qr.add_data(data)
        qr.make(fit=True)

        qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

        logo = Image.open(logo_path)

        qr_width, qr_height = qr_img.size

        # Resize logo
        logo_size = qr_width // 4
        logo = logo.resize((logo_size, logo_size))

        # Position logo at center
        pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)

        qr_img.paste(logo, pos)

        qr_img.save(filename)

        print(f"[SUCCESS] QR with logo saved as {filename}")

    except Exception as e:
        print(f"[ERROR] {e}")


# -----------------------------
# BATCH QR GENERATOR
# -----------------------------
def batch_generate(file_path, output_folder="qr_output"):
    try:
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)

        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        count = 0

        for i, line in enumerate(lines):
            data = line.strip()
            if data:
                filename = os.path.join(output_folder, f"qr_{i+1}.png")
                generate_qr(data, filename)
                count += 1

        print(f"\n[INFO] Total QR codes generated: {count}")

    except Exception as e:
        print(f"[ERROR] {e}")


# -----------------------------
# MENU SYSTEM
# -----------------------------
def menu():
    print("\n==== QR CODE GENERATOR ====")
    print("1. Generate simple QR")
    print("2. Generate QR with custom colors")
    print("3. Generate QR with logo")
    print("4. Batch generate QR from file")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        data = input("Enter text/URL: ")
        filename = input("Enter filename (e.g. qr.png): ")
        generate_qr(data, filename)

    elif choice == "2":
        data = input("Enter text/URL: ")
        filename = input("Enter filename: ")
        fill = input("Fill color (black default): ") or "black"
        back = input("Background color (white default): ") or "white"
        generate_qr(data, filename, fill, back)

    elif choice == "3":
        data = input("Enter text/URL: ")
        logo = input("Enter logo image path: ")
        filename = input("Enter output filename: ")
        generate_qr_with_logo(data, logo, filename)

    elif choice == "4":
        file_path = input("Enter text file path (one link per line): ")
        batch_generate(file_path)

    elif choice == "5":
        print("Exiting...")

    else:
        print("Invalid choice!")


# -----------------------------
# MAIN LOOP
# -----------------------------
if __name__ == "__main__":
    while True:
        menu()
