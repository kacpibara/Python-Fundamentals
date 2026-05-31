def caesar_cipher(text, step):
    encrypted_text = ''

    for char in text:
        if 'A' <= char <= 'Z':

            code = ord(char) - ord('A')
            code = (code + step) % 26
            encrypted_text += chr(code + ord('A'))
        elif(char == ' '):
            encrypted_text += ' '
    return encrypted_text

print(caesar_cipher("HELLO WORLD", 3))