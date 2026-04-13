# AetherText# 👻 AetherText
A Python utility that hides secret messages inside plain text using invisible Unicode characters.

### How it works
It converts your secret message into binary and maps it to `U+200B` and `U+200C` (Zero-width characters). These are invisible to the human eye in most text editors but can be read by Python!

### 🚀 Usage
1. Run `python aether.py`
2. Choose **Encode** to hide a message.
3. Choose **Decode** to read it back from `secret.txt`.
