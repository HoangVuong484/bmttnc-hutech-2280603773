class TranspotionCipher:
    def __init__(self, key):
        self.key = key

    def encrypt(self, plain_text):
        cipher_text = [''] * self.key
        for col in range(self.key):
            pointer = col
            while pointer < len(plain_text):
                cipher_text[col] += plain_text[pointer]
                pointer += self.key
        return ''.join(cipher_text)

    def decrypt(self, cipher_text):
        num_of_columns = int(len(cipher_text) / self.key)
        num_of_rows = self.key
        num_of_shaded_boxes = (num_of_columns * num_of_rows) - len(cipher_text)

        plain_text = [''] * num_of_columns
        col = 0
        row = 0

        for symbol in cipher_text:
            plain_text[col] += symbol
            col += 1

            if (col == num_of_columns) or (col == num_of_columns - 1 and row >= num_of_rows - num_of_shaded_boxes):
                col = 0
                row += 1
        return ''.join(plain_text)