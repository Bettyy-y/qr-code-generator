import qrcode
import os

def create_folder():
    if not os.path.exists("qr_codes"):
        os.makedirs("qr_codes")

def get_user_text():
    while True:
        text = input("Enter text or url: ").strip()

        if text:
            return text
        
        print("Text cannot be empty\n")

def get_filename():
    invalid_chars ='<>:"/|\\?*'
    while True:
        filename = input("Enter filename: ").strip()

        if not filename:
            print("It cannot be empty")
            continue
        if any(char in filename for char in invalid_chars):
            print("filename contains invalid characters")
            continue
        return filename


def get_unique_filename(filename):
    path = f"qr_codes/{filename}.png"

    if not os.path.exists(path):
        return path
    
    counter = 1

    while True:
        new_path = f"qr_codes/{filename}_{counter}.png"
        return new_path
    
    counter += 1

def generate_data(data, filepath):
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filepath)

def main():
    create_folder()
    print("---------QR Code Generator---------")

    while True:
        data = get_user_text()
        filename = get_filename()

        filepath = get_unique_filename(filename)

        generate_data(data, filepath)

        print("\n QR Code generated succesfully!")
        print(f"Saved as {filepath}\n")

        choice = input("Do you want to generate another?(y/n)").strip().lower()

        if choice != "y":
            print("Goodbye")
            break

if __name__ == "__main__":
    main()
