# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 06
- **Họ tên:** Trần Tuấn Minh
- **Lớp:** CNTT6
- **Link repository:** https://github.com/Session02/HCM_K25_CNTT6_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** Python 3.14

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_hoi_vien |O(n) |Duyệt n phần tử trong vòng lặp. |
| loc_trung |O(n²) |Vòng lặp n lần, mỗi lần `not in ket_qua` quét tuyến tính list kết quả (tối đa n phần tử). |
| goi_het |O(n²) |Vòng lặp n lần, mỗi lần `ds_cho.pop(0)` phải dồn cả list lên nên tốn O(n). |

## 4.2. Hàng hội viên chờ dùng máy

> Chấm trực tiếp trên file fitzone/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch tập có nút Hoàn tác

> Chấm trực tiếp trên file fitzone/lich_tap.py.

- [x] huy_tap
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file fitzone/lich_tap.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_tap, huy_tap xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file fitzone/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
from de_quy import la_doi_xung
print(la_doi_xung("abba"))
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Mã độ dài chẵn bị cắt ma[1:-1] đến chuỗi rỗng "" (độ dài 0), nhưng điều kiện dừng chỉ kiểm tra `len(ma) == 1` nên không dừng, rồi `ma[0]` trên chuỗi rỗng gây IndexError. Sửa thành `len(ma) <= 1`.
