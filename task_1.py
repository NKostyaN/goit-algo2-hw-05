import mmh3


class BloomFilter:
    def __init__(self, size, num_hashes):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def _hashes(self, item):
        result = []
        for i in range(self.num_hashes):
            hash_result = mmh3.hash(item, i) % self.size
            result.append(hash_result % self.size)
        return result

    def add(self, item):
        for index in self._hashes(item):
            self.bit_array[index] = 1

    def __contains__(self, item):
        return all(self.bit_array[i] for i in self._hashes(item))


def check_password_uniqueness(bloom: BloomFilter, passwords: list):
    result = {}
    for pwd in passwords:
        if not isinstance(pwd, str) or not pwd.strip():
            result[pwd] = "невірні дані"
            continue

        if pwd in bloom:
            result[pwd] = "вже використаний"
        else:
            result[pwd] = "унікальний"
            bloom.add(pwd)

    return result


if __name__ == "__main__":
    # Ініціалізація фільтра Блума
    bloom = BloomFilter(size=1000, num_hashes=3)

    # Додавання існуючих паролів
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)

    # Перевірка нових паролів
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest", 10, ""]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    # Виведення результатів
    for password, status in results.items():
        print(f"Пароль '{password}' - {status}.")
