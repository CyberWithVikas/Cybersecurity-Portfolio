# ecb_image_encoder
The project follows a modern dark-themed security dashboard design, making it useful for learning block cipher modes, image encryption, and cryptographic concepts.


# Technologies Used
Python
Tkinter
Pillow (PIL)
PyCryptodome
AES-128
ECB Mode

**How AES-ECB Works**

In ECB mode, the image's data is divided into 16-byte blocks because AES has a 128-bit block size.

Image
   ↓
RGB Pixel Data
   ↓
16-byte Blocks
   ↓
AES-128 + Secret Key
   ↓
Encrypted Blocks
   ↓
Encrypted Image


**Installation**

git clone https://github.com/hackingvichar-it/CipherVision-ECB.git

cd CipherVision-ECB

pip install -r requirements.txt

**RUN**
python3 cipher_vision_ecb.py
python cipher_vision_ecb.py
