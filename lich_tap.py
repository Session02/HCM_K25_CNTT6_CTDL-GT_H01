"""Mục 4.3 và 4.4: danh sách lịch tập trong ngày, có nút Hoàn tác và Làm lại."""

class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def clear(self):
            # HOAN_THIEN
            self.head = None
            self._size = 0


class LichTap:
    def __init__(self):
        self.ds_tap = []              # mã hội viên theo thứ tự đặt trong lịch tập
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_tap(self, ma_hoi_vien):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã hội viên vào cuối danh sách, ghi ("dat", ma_hoi_vien).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_tap.append(ma_hoi_vien)
        self._lich_su.push(("dat", ma_hoi_vien))
        # HOAN_THIEN (Mục 4.4)
        self._lam_lai.clear()

    def huy_tap(self, ma_hoi_vien):
        """Huỷ lần xuất hiện đầu tiên của ma_hoi_vien, ghi ("huy", ma_hoi_vien, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        # HOAN_THIEN
        if ma_hoi_vien not in self.ds_tap:
            return False
        vi_tri = self.ds_tap.index(ma_hoi_vien)
        self.ds_tap.pop(vi_tri)
        self._lich_su.push(("huy", ma_hoi_vien, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trạng thái trước thao tác đó, trả về mã hội viên.
        Không có thao tác nào thì trả None.
        Mục 4.4: đẩy bộ thao tác vừa bỏ vào _lam_lai."""
        # HOAN_THIEN
        if self._lich_su.size() == 0:
            return None
        ban_ghi = self._lich_su.pop()
        if ban_ghi[0] == "dat":
            self.ds_tap.pop()
        else:
            self.ds_tap.insert(ban_ghi[2], ban_ghi[1])
        self._lam_lai.push(ban_ghi)
        return ban_ghi[1]

    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_tap (không gọi dat_tap, huy_tap),
        đẩy chính bộ đó vào _lich_su một lần, trả về mã hội viên. _lam_lai rỗng thì trả None."""
        # HOAN_THIEN
        if self._lam_lai.size() == 0:
            return None
        ban_ghi = self._lam_lai.pop()
        if ban_ghi[0] == "dat":
            self.ds_tap.append(ban_ghi[1])
        else:
            self.ds_tap.pop(ban_ghi[2])
        self._lich_su.push(ban_ghi)
        return ban_ghi[1]
