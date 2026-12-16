"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng hội viên chờ dùng máy của phòng tập FitZone.

Hội viên đến trước được dùng máy trước. Mỗi phần tử trong hàng là mã hội viên (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (hội viên sắp được dùng máy)
        self.tail = None    # node cuối hàng (hội viên vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        # HOAN_THIEN
        node = Node(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:       # vừa lấy phần tử cuối cùng -> tail cũng phải về None
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Hội viên có mã hội viên value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # PHA_2
        truoc = None
        hien_tai = self.head
        while hien_tai is not None and hien_tai.value != value:
            truoc = hien_tai
            hien_tai = hien_tai.next
        if hien_tai is None:                # không có value trong hàng (kể cả hàng rỗng)
            return False
        if truoc is None:                   # node cần bỏ là node đầu
            self.head = hien_tai.next
        else:
            truoc.next = hien_tai.next
        if hien_tai is self.tail:           # node cần bỏ là node cuối -> lùi tail về node đứng trước
            self.tail = truoc
        self._size -= 1
        return True
