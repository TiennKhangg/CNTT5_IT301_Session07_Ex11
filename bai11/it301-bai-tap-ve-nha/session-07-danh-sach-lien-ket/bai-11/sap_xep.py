"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def _find_node(self, code):
        prev = None
        current = self.head
        prefix = f"{code} - "
        while current is not None:
            if current.value.startswith(prefix):
                return prev, current
            prev = current
            current = current.next
        return None, None

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()
        _, existing = self._find_node(code)
        if existing is not None:
            return f"Bài {code} đã có trong danh sách phát."

        value = f"{code} - {title}"
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1
        return f"Đã thêm: {value}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        after_code = after_code.strip().upper()
        code = code.strip().upper()
        title = title.strip()

        _, existing = self._find_node(code)
        if existing is not None:
            return f"Bài {code} đã có trong danh sách phát."

        _, anchor = self._find_node(after_code)
        if anchor is None:
            return f"Không tìm thấy bài {after_code} để chèn sau."

        value = f"{code} - {title}"
        node = Node(value, anchor.next)
        anchor.next = node
        if anchor is self.tail:
            self.tail = node
        self.size += 1
        return f"Đã chèn: {value} (sau {after_code})"

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        code = code.strip().upper()
        prev, node = self._find_node(code)
        if node is None:
            return f"Không tìm thấy bài {code} trong danh sách phát."
        if prev is None:
            return f"Bài {code} đã ở đầu danh sách phát."

        prev.next = node.next
        if node is self.tail:
            self.tail = prev
        node.next = self.head
        self.head = node
        return f"Đã đưa lên đầu: {node.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]
        lines = []
        current = self.head
        index = 1
        while current is not None:
            lines.append(f"{index}. {current.value}")
            current = current.next
            index += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
