import pytest

from ai_thong_ke import bo_phien_xong
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tien_sac import tien_sac
from tram_sac import TramSac


def test_hang_doi_xoa_cuoi_va_xoa_rong():
    hang = LinkedQueue()
    hang.enqueue("A")
    hang.enqueue("B")
    assert hang.roi_hang("B") is True
    assert hang.tail.value == "A"
    assert hang.dequeue() == "A"
    assert hang.tail is None
    assert hang.size() == 0
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        hang.dequeue()


def test_ngan_xep_clear_va_pop_rong():
    ngan_xep = LinkedStack()
    ngan_xep.push(1)
    ngan_xep.push(2)
    ngan_xep.clear()
    assert ngan_xep.is_empty()
    assert ngan_xep.size() == 0
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        ngan_xep.pop()


def test_lich_huy_nhieu_thao_tac_va_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.huy_lich("A")
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A", "B"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["B"]


def test_tram_luon_phien_uu_tien_va_thuong():
    tram = TramSac()
    for i in range(4):
        tram.xe_den(f"51K-100.{i:02d}", "15")
    tram.xe_den("30A-200.00", "80")
    assert [tram.goi_xe() for _ in range(5)] == [
        "51K-100.00",
        "51K-100.01",
        "51K-100.02",
        "30A-200.00",
        "51K-100.03",
    ]


def test_tram_rejects_pin_invalid_and_duplicate():
    tram = TramSac()
    tram.xe_den("51K-123.45", "15")
    with pytest.raises(ValueError, match="Pin phải là số nguyên"):
        tram.xe_den("30A-111.22", "15.5")
    with pytest.raises(ValueError, match="Xe đã có trong hàng chờ"):
        tram.xe_den("51k-123.45", "80")


def test_tien_sac_de_quy_va_bang_gia_tuy_chinh():
    assert tien_sac(35) == 137500
    assert tien_sac(5, [(5, 1000), (None, 2000)]) == 5000
    assert tien_sac(0) == 0


def test_bo_phien_xong_khong_sua_danh_sach():
    ds = [
        {"bien_so": "A", "trang_thai": "xong"},
        {"bien_so": "B", "trang_thai": "dang_sac"},
    ]
    assert bo_phien_xong(ds) == [ds[1]]
    assert ds[0]["trang_thai"] == "xong"