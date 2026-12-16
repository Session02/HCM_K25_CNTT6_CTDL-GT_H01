"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục fitzone: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_hoi_vien_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    for ma in ["GY-111", "GY-222", "GY-333"]:
        q.enqueue(ma)
    assert q.roi_hang("GY-333") is True
    assert q.to_list() == ["GY-111", "GY-222"]
    assert q.tail.value == "GY-222"          # tail phải lùi về node đứng trước
    q.enqueue("GY-444")                       # thêm mới sau khi hội viên cuối rời hàng
    assert q.to_list() == ["GY-111", "GY-222", "GY-444"]
    assert q.size() == 3


def test_roi_hoi_vien_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("GY-111")
    q.enqueue("GY-222")
    assert q.roi_hang("GY-111") is True
    assert q.head.value == "GY-222"           # head phải dời sang node kế tiếp
    assert q.size() == 1
    assert q.dequeue() == "GY-222"            # hội viên tiếp theo được lấy ra
    assert q.is_empty() and q.tail is None
