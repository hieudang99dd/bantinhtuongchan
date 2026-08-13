import streamlit as st
import math
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Cấu hình trang Web
st.set_page_config(
    page_title="Tool Tính Toán Tường Chắn",
    page_icon="🏗️",
    layout="wide"
)

st.title("🏗️ Tool Tính Toán & Kiểm Tra Ổn Định Tường Chắn")
st.write("Công cụ tự động kiểm tra ổn định chống lật, chống trượt và sức chịu tải nền đất.")

# --- SIDEBAR: NHẬP THÔNG SỐ ---
st.sidebar.header("⚙️ Thông Số Đầu Vào")

st.sidebar.subheader("1. Hình học tường")
# Thêm min_value để tránh người dùng nhập số <= 0
H = st.sidebar.number_input("Chiều cao tường H (m)", min_value=0.1, value=4.0, step=0.1)
B = st.sidebar.number_input("Chiều rộng đáy B (m)", min_value=0.1, value=2.2, step=0.1)
gamma_c = st.sidebar.number_input("Dung trọng bê tông (kN/m³)", min_value=1.0, value=24.0)

st.sidebar.subheader("2. Đất đắp sau tường")
gamma_s = st.sidebar.number_input("Dung trọng đất γ (kN/m³)", min_value=1.0, value=18.0)
phi = st.sidebar.number_input("Góc ma sát trong φ (°)", min_value=1.0, max_value=89.0, value=30.0)
q_sur = st.sidebar.number_input("Hoạt tải bề mặt q (kPa)", min_value=0.0, value=10.0)

st.sidebar.subheader("3. Địa chất móng")
c = st.sidebar.number_input("Lực dính c (kPa)", min_value=0.0, value=0.0)
mu = st.sidebar.number_input("Hệ số ma sát đáy μ", min_value=0.01, value=0.45)
q_allow = st.sidebar.number_input("Sức chịu tải cho phép [q] (kPa)", min_value=1.0, value=180.0)

# --- THUẬT TOÁN TÍNH TOÁN ---
phi_rad = math.radians(phi)
W_wall = H * B * gamma_c
x_w = B / 2.0

Ka = math.tan(math.radians(45 - phi / 2)) ** 2
P_earth = 0.5 * Ka * gamma_s * (H ** 2)
y_earth = H / 3.0

P_sur = Ka * q_sur * H
y_sur = H / 2.0

P_total_h = P_earth + P_sur
M_overturning = (P_earth * y_earth) + (P_sur * y_sur)

V_total = W_wall
M_resisting = W_wall * x_w

# Bẫy lỗi chia cho 0
FS_ot = (M_resisting / M_overturning) if M_overturning > 0 else float('inf')
F_resisting_slide = (V_total * mu) + (c * B)
FS_sd = (F_resisting_slide / P_total_h) if P_total_h > 0 else float('inf')

M_net = M_resisting - M_overturning
x_R = M_net / V_total if V_total > 0 else 0
e = (B / 2.0) - x_R

# Xử lý trường hợp tường bị lật hoàn toàn (x_R <= 0)
if x_R <= 0:
    q_max, q_min = 0.0, 0.0
    st.error("🚨 Tường đã bị lật hoàn toàn! Vui lòng tăng kích thước đáy B hoặc giảm chiều cao H.")
else:
    if abs(e) <= B / 6.0:
        q_max = (V_total / B) * (1 + (6 * e / B))
        q_min = (V_total / B) * (1 - (6 * e / B))
    else:
        q_max = (2 * V_total) / (3 * x_R)
        q_min = 0.0

# --- HIỂN THỊ HÌNH VẼ MATPLOTLIB ---
col_chart, col_results = st.columns([2, 1])

with col_chart:
    st.subheader("📊 Mô Hình Trực Quan")
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Tường
    wall_rect = patches.Rectangle((0, 0), B, H, linewidth=2, edgecolor='black', facecolor='#b0bec5')
    ax.add_patch(wall_rect)
    
    # Đất
    earth_poly = patches.Polygon([[B, 0], [B + 1.5, 0], [B + 1.5, H], [B, H]], facecolor='#d7ccc8', alpha=0.6)
    ax.add_patch(earth_poly)
    
    # Force Vectors
    ax.annotate('', xy=(x_w, 0.2), xytext=(x_w, H/2), arrowprops=dict(facecolor='green', width=2))
    ax.annotate('', xy=(B, y_earth), xytext=(B + 1.0, y_earth), arrowprops=dict(facecolor='red', width=2))
    
    # Vẽ đa giác ứng suất nếu tường chưa lật
    if x_R > 0:
        max_plot_depth = 1.0
        scale = max_plot_depth / max(q_max, q_allow, 1.0)
        depth_qmax = -q_max * scale
        depth_qmin = -q_min * scale
        
        stress_poly = patches.Polygon([[0, 0], [0, depth_qmax], [B, depth_qmin], [B, 0]], 
                                      facecolor='#81d4fa', edgecolor='#0288d1', alpha=0.5, hatch='//')
        ax.add_patch(stress_poly)
    
    ax.plot([0, B], [0, 0], 'k-', linewidth=2)
    # Chỉ vẽ điểm hợp lực nếu tường chưa lật
    if x_R > 0:
        ax.plot(x_R, 0, 'ro', markersize=8)
    
    ax.set_xlim(-0.8, B + 1.8)
    ax.set_ylim(-1.5, H + 0.8)
    ax.set_aspect('equal')
    ax.grid(True, linestyle=':', alpha=0.6)
    
    st.pyplot(fig)

# --- BẢNG KẾT QUẢ KIỂM TRA ---
with col_results:
    st.subheader("📋 Kết Quả Kiểm Tra")
    
    if FS_ot >= 1.5:
        st.success(f"1. Chống lật: FS = {FS_ot:.2f} ≥ 1.50 (ĐẠT)")
    else:
        st.error(f"1. Chống lật: FS = {FS_ot:.2f} < 1.50 (KHÔNG ĐẠT)")
        
    if FS_sd >= 1.5:
        st.success(f"2. Chống trượt: FS = {FS_sd:.2f} ≥ 1.50 (ĐẠT)")
    else:
        st.error(f"2. Chống trượt: FS = {FS_sd:.2f} < 1.50 (KHÔNG ĐẠT)")
    
    # Chỉ xét độ lệch tâm và ứng suất nếu chưa lật
    if x_R > 0:
        if abs(e) <= B / 6:
            st.success(f"3. Độ lệch tâm: e = {e:.3f}m ≤ {B/6:.3f}m (ĐẠT)")
        else:
            st.warning(f"3. Độ lệch tâm: e = {e:.3f}m (TÁCH ĐÁY)")
            
        if q_max <= q_allow:
            st.success(f"4. Ứng suất đáy: q_max = {q_max:.1f} kPa ≤ {q_allow} kPa (ĐẠT)")
        else:
            st.error(f"4. Ứng suất đáy: q_max = {q_max:.1f} kPa > {q_allow} kPa (KHÔNG ĐẠT)")
    else:
        st.error("3. Độ lệch tâm: Tường đã lật")
        st.error("4. Ứng suất đáy: Không thể xác định")
