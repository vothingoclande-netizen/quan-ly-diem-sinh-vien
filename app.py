import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# 1. TẠO DỮ LIỆU SINH VIÊN
# =========================
du_lieu = {
    "Ho_ten": [
        "Nguyễn Văn An", "Trần Thị Bình", "Lê Minh Chi", "Phạm Quốc Dũng",
        "Hoàng Thu Hà", "Võ Thị Lan", "Đặng Quang Minh", "Bùi Thành Nam",
        "Đỗ Mỹ Phúc", "Nguyễn Hoàng Trang"
    ],
    "Chuyen_can": [9.0, 8.5, 7.5, 9.5, 8.0, 7.0, 9.0, 8.0, 8.5, 9.5],
    "Giua_ky":    [8.0, 9.0, 7.0, 8.5, 8.0, 6.5, 9.5, 7.5, 8.0, 9.0],
    "Cuoi_ky":    [8.5, 8.0, 7.5, 9.0, 7.0, 6.0, 8.5, 8.0, 7.5, 9.5]
}

df = pd.DataFrame(du_lieu)

# =========================
# 2. TÍNH ĐIỂM TỔNG KẾT
# =========================
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# =========================
# 3. XẾP LOẠI SINH VIÊN
# =========================
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# =========================
# 4. THỐNG KÊ ĐIỂM
# =========================
diem_trung_binh = df["Tong_ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = int((df["Tong_ket"] >= 5).sum())

# =========================
# 5. GIAO DIỆN STREAMLIT
# =========================
st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="📚", layout="wide")

st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.caption("Ứng dụng quản lý điểm và thống kê kết quả học tập")

st.subheader("1. Bảng điểm sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

st.subheader("2. Thống kê kết quả học tập")
cot1, cot2, cot3, cot4 = st.columns(4)
cot1.metric("Điểm trung bình lớp", f"{diem_trung_binh:.2f}")
cot2.metric("Điểm cao nhất", f"{sinh_vien_cao_nhat['Tong_ket']:.2f}")
cot3.metric("Điểm thấp nhất", f"{sinh_vien_thap_nhat['Tong_ket']:.2f}")
cot4.metric("Số sinh viên đạt", f"{so_sinh_vien_dat}/ {len(df)}")

st.write(
    f"**Sinh viên có điểm cao nhất:** {sinh_vien_cao_nhat['Ho_ten']} "
    f"({sinh_vien_cao_nhat['Tong_ket']:.2f} điểm – {sinh_vien_cao_nhat['Xep_loai']})."
)
st.write(
    f"**Sinh viên có điểm thấp nhất:** {sinh_vien_thap_nhat['Ho_ten']} "
    f"({sinh_vien_thap_nhat['Tong_ket']:.2f} điểm – {sinh_vien_thap_nhat['Xep_loai']})."
)

st.subheader("3. Tra cứu điểm theo sinh viên")
ten_duoc_chon = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_duoc_chon].iloc[0]

a, b, c, d, e = st.columns(5)
a.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
b.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
c.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")
d.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")
e.metric("Xếp loại", sv["Xep_loai"])

st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="#5B9BD5")
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.35)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# =========================
# 6. THÔNG TIN NGƯỜI TẠO
# =========================
st.markdown("---")
st.caption("Người thực hiện: Võ Thị Ngọc Lan | MSSV: [042308006433]")
