class DrugArray:
    def __init__(self, capacity=1):
        self._capacity = capacity
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0
        self.checks = 0

    def size(self):
        return self._size

    def capacity(self):
        return self._capacity

    def get(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("Chỉ số ngoài phạm vi")
        return self._data[index]

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
            self.copies += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        target = code.strip().upper()
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0] == target:
                return i
        return -1

    def items(self):
        result = []
        for i in range(self._size):
            result.append(self._data[i])
        return result


def make_shelf():
    shelf = DrugArray(4)
    shelf.append(["LC101", "Panadol Extra", 24])
    shelf.append(["LC102", "Berberin", 15])
    shelf.append(["LC103", "Vitamin C 500mg", 40])
    return shelf


def normalize_code(code_text):
    code = str(code_text).strip().upper()
    if len(code) < 3 or not code.isalnum():
        raise ValueError("Mã thuốc không hợp lệ")
    return code


def parse_boxes(boxes_text):
    clean = str(boxes_text).strip()
    if not clean.isdigit() or int(clean) <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    return int(clean)


def import_drug(shelf, code_text, name_text, boxes_text):
    code = normalize_code(code_text)
    boxes = parse_boxes(boxes_text)
    idx = shelf.find(code)
    if idx != -1:
        drug = shelf.get(idx)
        drug[2] += boxes
        return False, code, drug[2]
    name = str(name_text).strip()
    if name == "":
        raise ValueError("Tên thuốc không được để trống")
    shelf.append([code, name, boxes])
    return True, code, boxes


def sell_drug(shelf, code_text, boxes_text):
    code = normalize_code(code_text)
    boxes = parse_boxes(boxes_text)
    idx = shelf.find(code)
    if idx == -1:
        raise ValueError("Không có mã thuốc này trên quầy")
    drug = shelf.get(idx)
    if boxes > drug[2]:
        raise ValueError("Số hộp bán vượt quá tồn kho")
    drug[2] -= boxes
    return code, drug[2]