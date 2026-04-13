import sys

class AetherText:
    # We use two different invisible unicode characters to represent 0 and 1
    ZERO = "\u200b" # Zero-width space
    ONE = "\u200c"  # Zero-width non-joiner

    @staticmethod
    def encode(visible_text, secret_msg):
        # Convert secret message to binary
        binary_secret = ''.join(format(ord(c), '08b') for c in secret_msg)
        # Map 0s and 1s to invisible characters
        invisible_data = binary_secret.replace('0', AetherText.ZERO).replace('1', AetherText.ONE)
        return visible_text + invisible_data

    @staticmethod
    def decode(encoded_text):
        # Extract only our invisible characters
        invisible_data = "".join([c for c in encoded_text if c in [AetherText.ZERO, AetherText.ONE]])
        if not invisible_data:
            return "No secret message found."
        
        # Convert invisible characters back to 0s and 1s
        binary_data = invisible_data.replace(AetherText.ZERO, '0').replace(AetherText.ONE, '1')
        
        # Convert binary back to text
        chars = [chr(int(binary_data[i:i+8], 2)) for i in range(0, len(binary_data), 8)]
        return "".join(chars)

if __name__ == "__main__":
    print("--- 👻 AetherText: Invisible Messaging ---")
    mode = input("Choose (E)ncode or (D)ecode: ").upper()

    if mode == 'E':
        cover = input("Enter visible text (e.g., 'Hello'): ")
        secret = input("Enter secret message to hide: ")
        result = AetherText.encode(cover, secret)
        with open("secret.txt", "w", encoding="utf-8") as f:
            f.write(result)
        print("✅ Done! 'secret.txt' created. It looks normal, but the ghost is inside.")
    
    elif mode == 'D':
        try:
            with open("secret.txt", "r", encoding="utf-8") as f:
                content = f.read()
            print(f"🔓 Decoded Secret: {AetherText.decode(content)}")
        except FileNotFoundError:
            print("❌ 'secret.txt' not found.")
