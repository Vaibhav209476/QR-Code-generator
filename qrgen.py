# QR Code Generator
Generate QR codes in the terminal, or export as PNG/SVG.

## Setup
```bash
pip install qrcode[pil] pillow    # for PNG output
```

## Usage
```bash
python qrgen.py text "https://github.com"
python qrgen.py text "Hello World" --out hello.png
python qrgen.py wifi "MyNetwork" "mypassword"
python qrgen.py vcard "Alice Smith" "+1234567890" "alice@example.com"
```
