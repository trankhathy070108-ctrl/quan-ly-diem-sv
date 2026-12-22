mport streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="QUẢN LÝ ĐIỂM SINH VIÊN", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

# 1. Tạo frame
tieude = ["Họ và tên:", "Điểm chuyên cần:", "Điểm giữa kì: ", "Điểm cuối kì: "]
nguoi1 = ["Anh", 8, 5, 7]
nguoi2 = ["Bình", 7, 5, 8]
nguoi3 = ["Công", 2, 5, 9]
nguoi4 = ["Dung", 10, 9, 9]
nguoi5 = ["Đào", 9, 8, 7]
nguoi6 = ["Hiếu", 8.4, 8.4, 8.4]
nguoi7 = ["Nga", 5, 9, 9.5]
nguoi8 = ["Nhung", 10, 10, 9]
nguoi9 = ["My", 9.5, 9.5, 10]
nguoi10 = ["Tiến", 9, 10, 9.5]
ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]

# 2. Tính điểm tổng kết
df = pd.DataFrame(ds, columns=["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ"])
df["Tong_ket"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
).round(2)

# 3. Xếp loại sinh viên (giữ đúng logic round() trong code của bạn)
def xep_loai_tu_row(row):
    dtk = round(0.2 * row["Chuyên cần"] + 0.3 * row["Giữa kỳ"] + 0.5 * row["Cuối kỳ"])
    if 8.5 <= dtk:
        return "Giỏi"
    elif 7 <= dtk < 8.5:
        return "Khá"
    elif 5.0 <= dtk < 7:
        return "Trung bình"
    return "Yếu"

df["Xếp loại"] = df.apply(xep_loai_tu_row, axis=1)

# Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Thống kê
dtb = round(df["Tong_ket"].mean(), 2)
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{dtb:.2f}")
c2.metric("Sinh viên cao điểm nhất", f"{sv_cao_nhat['Họ tên']} ({sv_cao_nhat['Tong_ket']})")
c3.metric("Sinh viên thấp điểm nhất", f"{sv_thap_nhat['Họ tên']} ({sv_thap_nhat['Tong_ket']})")
c4.metric("Số sinh viên đạt", f"{so_sv_dat}/{len(df)}")

# Selectbox chọn 1 sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Họ tên"].tolist())
sv = df[df["Họ tên"] == ten_chon].iloc[0]
st.write(
    f"**Chuyên cần:** {sv['Chuyên cần']} | "
    f"**Giữa kỳ:** {sv['Giữa kỳ']} | "
    f"**Cuối kỳ:** {sv['Cuối kỳ']} | "
    f"**Tổng kết:** {sv['Tong_ket']} | "
    f"**Xếp loại:** {sv['Xếp loại']}"
)

# 5. Trực quan hoá
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Họ tên"], df["Tong_ket"])
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)

# Footer chữ nhỏ ở cuối trang
st.markdown(
    "<p style='font-size:12px; color:gray; text-align:center;'>
"Người thực hiện: Trần Kha Thi- MSSV: [082308004363]"
    "</p>",
    unsafe_allow_html=True,
)
