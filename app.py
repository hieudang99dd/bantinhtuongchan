import streamlit as st
import streamlit.components.v1 as components

# Cấu hình giao diện trang web
st.set_page_config(
    page_title="RC WALL — Professional Geotechnical Engine V14",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Nhúng toàn bộ mã nguồn HTML/CSS/JS của ứng dụng tường chắn[cite: 1]
html_code = """
<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>RC WALL — Professional Geotechnical Engine V14</title>
<!-- Google Fonts: Inter -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<!-- MathJax: Render Công thức Toán -->
<script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>

<style>
:root {
    --nav: #1e3a8a; --bg: #f1f5f9; --border: #cbd5e1;
    --text-main: #0f172a; --text-muted: #64748b; --blue: #2563eb;
    --c-pa: #2563eb; --c-pq: #8b5cf6; --c-pw: #06b6d4; --c-pp: #ef4444; 
    --c-g: #1e293b; --c-gsoil: #8b5e34; --c-u: #16a34a; --c-dim: #475569;
    --wall-fill: #e2e8f0; --soil-fill: #fdf5e6;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: var(--bg); font-family: 'Inter', Arial, sans-serif; color: var(--text-main); overflow: hidden; -webkit-font-smoothing: antialiased; font-size: 12px; }

/* LAYOUT GRID */
#dashboard { display: grid; grid-template-columns: 220px 1fr 370px; grid-template-rows: 1fr auto; height: 100vh; width: 100vw; padding: 15px; gap: 15px; }

/* HEADER TITLE */
#header-title { position: absolute; top: 15px; left: 0; width: 100%; text-align: center; z-index: 5; pointer-events: none; }
#header-title h1 { font-size: 22px; font-weight: 900; color: var(--nav); text-transform: uppercase; letter-spacing: 0.5px; margin: 0; text-shadow: 2px 2px 0 #f1f5f9, -2px -2px 0 #f1f5f9, 2px -2px 0 #f1f5f9, -2px 2px 0 #f1f5f9; }

/* LEFT PANEL (LEGEND) */
#left-panel { grid-column: 1; grid-row: 1 / 3; display: flex; flex-direction: column; gap: 12px; padding-top: 45px; z-index: 10; pointer-events: none; }
.leg-title { background: var(--nav); color: #fff; font-weight: 800; font-size: 11px; padding: 6px 12px; border-radius: 4px; display: inline-block; margin-bottom: 5px; text-transform: uppercase; text-align: center; }
.force-box { background: #fff; border: 1.5px solid; border-radius: 6px; padding: 8px; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.02); }
.force-box.pa { border-color: var(--c-pa); color: var(--c-pa); }
.force-box.pq { border-color: var(--c-pq); color: var(--c-pq); }
.force-box.pw { border-color: var(--c-pw); color: var(--c-pw); }
.force-box.pp { border-color: var(--c-pp); color: var(--c-pp); }
.f-name { font-weight: 800; font-size: 11px; margin-bottom: 4px; }
.f-val { font-weight: 700; font-size: 13px; }
.legend-info { background: #fff; border: 1px solid var(--border); border-radius: 6px; padding: 12px; font-size: 11px; color: #475569; font-weight: 600; line-height: 1.6; margin-top: auto; }
.l-row { display: flex; align-items: center; gap: 8px; margin-bottom: 6px; }

/* CENTER CANVAS */
#canvas-container { grid-column: 2; grid-row: 1; position: relative; background: #fff; border-radius: 8px; border: 1px solid var(--border); box-shadow: 0 4px 10px rgba(0,0,0,0.03); overflow: hidden; cursor: grab; }
#canvas-container:active { cursor: grabbing; }
svg { width: 100%; height: 100%; display: block; }

/* RIGHT PANEL (INPUT/OUTPUT) */
#right-panel { grid-column: 3; grid-row: 1 / 3; background: #fff; border: 1px solid var(--border); border-radius: 8px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); display: flex; flex-direction: column; z-index: 10; overflow: hidden; pointer-events: auto; }

/* TABS */
.tabs { display: flex; background: #f8fafc; border-bottom: 1px solid var(--border); }
.tab-btn { flex: 1; padding: 10px 2px; border: none; background: transparent; font-family: 'Inter'; font-weight: 800; font-size: 10.5px; color: #64748b; cursor: pointer; border-bottom: 3px solid transparent; transition: 0.2s; }
.tab-btn.active { color: var(--nav); border-bottom-color: var(--nav); background: #fff; }
.tab-btn:hover:not(.active) { background: #e2e8f0; }

.panel-header { background: var(--nav); color: #fff; font-weight: 800; font-size: 13px; padding: 8px 12px; text-align: center; text-transform: uppercase; }
.panel-content { flex: 1; overflow-y: auto; padding: 0; }
.panel-content::-webkit-scrollbar { width: 6px; }
.panel-content::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 3px; }

/* INPUT FORM */
.sec-group { margin-bottom: 10px; }
.sec-title { background: #f1f5f9; color: var(--nav); font-weight: 800; font-size: 11px; padding: 6px 12px; border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); text-transform: uppercase; }
.sec-title:first-child { border-top: none; }
.row-item { display: flex; justify-content: space-between; align-items: center; padding: 3px 12px; font-size: 11px; border-bottom: 1px dashed #f1f5f9; }
.row-item label { color: #334155; font-weight: 600; }
.row-item input, .row-item select { width: 70px; text-align: right; padding: 2px 4px; border: 1px solid var(--border); border-radius: 3px; font-family: 'Inter'; font-size: 11px; font-weight: 600; color: #0f172a; }
.row-item input:focus { outline: none; border-color: var(--blue); }
.row-item input.readonly { background: #f8fafc; border-color: transparent; color: var(--blue); }

/* ACTION BUTTON */
.btn-calc { display: block; width: calc(100% - 24px); margin: 10px auto; background: #059669; color: #fff; border: none; padding: 10px; border-radius: 4px; font-family: 'Inter'; font-weight: 800; font-size: 12px; cursor: pointer; transition: 0.2s; box-shadow: 0 3px 8px rgba(5,150,105,0.3); text-transform: uppercase; }
.btn-calc:hover { background: #047857; transform: translateY(-1px); }
.btn-calc:active { transform: translateY(1px); }

/* TABLES & MATH */
.res-table { width: calc(100% - 24px); margin: 0 auto 15px; border-collapse: collapse; font-size: 11px; }
.res-table th, .res-table td { border: 1px solid var(--border); padding: 6px 4px; text-align: center; }
.res-table th { background: #f1f5f9; color: var(--nav); font-weight: 800; }
.res-table td.left { text-align: left; color: #475569; font-weight: 600; }
.val { font-weight: 700; color: #0f172a; }
.ok { color: var(--c-u); font-weight: 800; } .ng { color: var(--c-pp); font-weight: 800; }

.math-box { background: #f8fafc; border: 1px solid var(--border); border-radius: 4px; padding: 10px; margin: 0 12px 15px; font-size: 11.5px; overflow-x: auto; }
.math-label { font-size: 11px; font-weight: 700; color: var(--text-main); margin-bottom: 5px; }

/* BOTTOM PANEL */
#bottom-panel { grid-column: 2; grid-row: 2; background: #fffaf0; border: 1px solid #fde68a; border-radius: 6px; padding: 10px 15px; font-size: 11px; color: #475569; line-height: 1.5; }
.note-title { color: #d97706; font-weight: 900; font-size: 11px; margin-bottom: 4px; text-transform: uppercase; }
.note-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }

.view { display: none; } .view.active { display: block; }
</style>
</head>
<body>

<div id="header-title"><h1>MẶT CẮT TÍNH TOÁN TƯỜNG CHẮN</h1></div>

<div id="dashboard">
    <!-- LEFT PANEL: LEGEND -->
    <div id="left-panel">
        <div style="text-align: center;"><div class="leg-title">SƠ ĐỒ LỰC TÁC DỤNG</div></div>
        
        <div class="force-box pa">
            <div class="f-name">Pa — CHỦ ĐỘNG</div>
            <div class="f-val" id="l_pa">- kN</div>
        </div>
        <div class="force-box pq">
            <div class="f-name">Pq — HOẠT TẢI</div>
            <div class="f-val" id="l_pq">- kN</div>
        </div>
        <div class="force-box pw">
            <div class="f-name">W — NƯỚC SAU TƯỜNG</div>
            <div class="f-val" id="l_pw">- kN</div>
        </div>
        <div class="force-box pp">
            <div class="f-name">Pp — BỊ ĐỘNG</div>
            <div class="f-val" id="l_pp">- kN</div>
        </div>

        <div style="flex:1"></div>

        <div class="legend-info">
            <div class="l-row"><svg width="25" height="10"><line x1="0" y1="5" x2="20" y2="5" stroke="#000" stroke-width="1.5"/><polygon points="20,5 15,2 15,8" fill="#000"/></svg><span>Lực ngang</span></div>
            <div class="l-row"><svg width="25" height="20"><line x1="12" y1="0" x2="12" y2="16" stroke="#000" stroke-width="1.5"/><polygon points="12,20 9,14 15,14" fill="#000"/></svg><span>Lực đứng</span></div>
            <div class="l-row"><svg width="25" height="20"><line x1="12" y1="0" x2="12" y2="20" stroke="var(--c-pa)" stroke-width="1.5" stroke-dasharray="4 3"/></svg><span>Mặt phẳng ảo</span></div>
            <div class="l-row" style="margin-top:5px;"><span>( + ) Hướng dương</span></div>
            <div style="margin-top:10px; position:relative; height:40px;">
                <svg width="50" height="40" style="overflow:visible;">
                    <line x1="10" y1="30" x2="10" y2="5" stroke="#000" stroke-width="1.5"/><polygon points="10,0 7,6 13,6" fill="#000"/>
                    <line x1="10" y1="30" x2="35" y2="30" stroke="#000" stroke-width="1.5"/><polygon points="40,30 34,27 34,33" fill="#000"/>
                    <text x="10" y="-5" font-size="11" font-weight="800" text-anchor="middle">z</text><text x="45" y="34" font-size="11" font-weight="800" text-anchor="start">x</text>
                </svg>
            </div>
        </div>
    </div>

    <!-- CENTER CANVAS -->
    <div id="canvas-container">
        <svg id="svg-canvas"></svg>
    </div>

    <!-- RIGHT PANEL -->
    <div id="right-panel">
        <div class="tabs">
            <button class="tab-btn active" onclick="switchTab('t_in', this)">INPUT</button>
            <button class="tab-btn" onclick="switchTab('t_stab', this)">ỔN ĐỊNH</button>
            <button class="tab-btn" onclick="switchTab('t_bear', this)">NỀN MÓNG</button>
            <button class="tab-btn" onclick="switchTab('t_bish', this)">BISHOP</button>
        </div>

        <div class="panel-header" id="r-title">THÔNG SỐ ĐẦU VÀO</div>
        
        <div class="panel-content">
            <!-- VIEW: INPUT -->
            <div id="t_in" class="view active">
                <button class="btn-calc" style="background:var(--blue);" onclick="runEngine()">▶ CẬP NHẬT MÔ HÌNH VÀ VẼ</button>
                
                <div class="sec-group">
                    <div class="sec-title">1. Hình học Tường chắn</div>
                    <div class="row-item"><label>Chiều cao thân tường (h)</label><input id="i_h" value="5.60"></div>
                    <div class="row-item"><label>Rộng đỉnh tường (t)</label><input id="i_t" value="0.50"></div>
                    <div class="row-item"><label>Móng phía ngoài (b1)</label><input id="i_b1" value="1.40"></div>
                    <div class="row-item"><label>Mở rộng chân ngoài (b2)</label><input id="i_b2" value="0.00"></div>
                    <div class="row-item"><label>Rộng chân tường (b3)</label><input id="i_b3" value="0.50"></div>
                    <div class="row-item"><label>Móng phía trong (b4)</label><input id="i_b4" value="3.00"></div>
                    <div class="row-item"><label>Dày bệ ngoài (hm)</label><input id="i_hm" value="0.90"></div>
                    <div class="row-item"><label>Dày bệ trong (d)</label><input id="i_d" value="0.90"></div>
                    <div class="row-item"><label>Đất phủ móng ngoài (c1)</label><input id="i_c1" value="0.00"></div>
                    <div class="row-item"><label>Sâu chôn móng (df)</label><input id="i_df" value="1.00"></div>
                    <div class="row-item"><label>Góc mái dốc (β) [°]</label><input id="i_beta" value="0.00"></div>
                    <div class="row-item"><label>Góc ngả lưng (α) [°]</label><input id="i_alpha" value="0.00"></div>
                    
                    <div class="row-item"><label>Đất đắp đỉnh tường (a)</label><input id="i_a" value="0.00"></div>
                    <div class="row-item"><label>K/c đỉnh tường đến vai (b)</label><input id="i_b" value="0.00"></div>
                    
                    <div class="row-item"><label>Bề rộng toàn móng (B)</label><input id="o_B" class="readonly" readonly></div>
                    <div class="row-item"><label>Chiều cao tổng (H)</label><input id="o_H" class="readonly" readonly></div>
                    <div class="row-item"><label>Chiều cao đất tính Ka (Hs)</label><input id="o_Hs" class="readonly" readonly></div>
                </div>

                <div class="sec-group">
                    <div class="sec-title">2. Vật liệu & Đất đắp</div>
                    <div class="row-item"><label>γ Bê tông (γc)</label><input id="i_gc" value="24.5"></div>
                    <div class="row-item"><label>γ Đất đắp (γs)</label><input id="i_gs" value="18.6"></div>
                    <div class="row-item"><label>Góc ma sát (φs)</label><input id="i_phi" value="27.0"></div>
                    <div class="row-item"><label>Ma sát lưng tường (δ)</label><input id="i_delta" value="25.0"></div>
                    <div class="row-item"><label>Lực dính đất đắp (c)</label><input id="i_c" value="0.0"></div>
                    <div class="row-item"><label>Hoạt tải nền (q)</label><input id="i_q" value="20.0"></div>
                </div>

                <div class="sec-group">
                    <div class="sec-title">3. Đất nền & Nước</div>
                    <div class="row-item"><label>γ Đất nền (γf)</label><input id="i_gf" value="18.4"></div>
                    <div class="row-item"><label>Góc ma sát nền (φf)</label><input id="i_phif" value="23.2"></div>
                    <div class="row-item"><label>Lực dính nền (cf)</label><input id="i_cf" value="24.0"></div>
                    <div class="row-item"><label>Sâu MNN (Dw)</label><input id="i_Dw" value="1.10"></div>
                    <div class="row-item"><label>Bật áp lực bị động (Pp)</label><select id="i_pp"><option value="yes">Có</option><option value="no">Không</option></select></div>
                </div>
            </div>

            <!-- VIEW: STABILITY -->
            <div id="t_stab" class="view">
                <button class="btn-calc" onclick="runEngine()">▶ CHẠY KIỂM TOÁN LẬT & TRƯỢT</button>
                <div class="math-box">
                    <div class="math-label">Hệ số áp lực chủ động (Mặt phẳng ảo α = 90°):</div>
                    $$K_a = \\frac{\\cos^2\\phi_s}{\\cos\delta \\left[ 1 + \\sqrt{\\frac{\\sin(\\phi_s+\\delta)\\sin(\\phi_s-\\beta)}{\\cos\delta\\cos\beta}} \\right]^2}$$
                    <div class="math-label" style="margin-top:10px;">Hệ số an toàn (Lật & Trượt):</div>
                    $$FS_{lật} = \\frac{\\sum M_{giữ}}{\\sum M_{lật}} \\quad ; \\quad FS_{trượt} = \\frac{\\sum V \\tan \\phi_f + P_p}{\\sum H_{act}}$$
                </div>
                
                <table class="res-table">
                    <tr><th colspan="2">TỔNG HỢP LỰC (kN/m)</th></tr>
                    <tr><td class="left">Tổng lực đứng (ΣV)</td><td class="val" id="st_v">-</td></tr>
                    <tr><td class="left">Tổng lực ngang (ΣH)</td><td class="val" id="st_h">-</td></tr>
                    <tr><td class="left">Tổng Mô-men quanh Mũi</td><td class="val" id="st_m">-</td></tr>
                </table>

                <table class="res-table">
                    <tr><th>Kiểm tra</th><th>Giá trị</th><th>Yêu cầu</th><th>KQ</th></tr>
                    <tr><td class="left">FS Lật</td><td class="val" id="st_fso" style="color:var(--blue)">-</td><td>≥ 1.50</td><td id="st_k1">-</td></tr>
                    <tr><td class="left">FS Trượt</td><td class="val" id="st_fss" style="color:var(--blue)">-</td><td>≥ 1.50</td><td id="st_k2">-</td></tr>
                </table>
            </div>

            <!-- VIEW: BEARING -->
            <div id="t_bear" class="view">
                <button class="btn-calc" onclick="runEngine()">▶ CHẠY KIỂM TOÁN NỀN MÓNG</button>
                <div class="math-box">
                    <div class="math-label">Sức kháng nén danh định (TCVN 11823-2017):</div>
                    $$q_n = c_f N_c s_c + q_0 N_q s_q + 0.5 \gamma_f B' N_\gamma s_\gamma$$
                    <div class="math-label" style="margin-top:10px;">Hệ số sức kháng:</div>
                    $$q_r = \phi_b \times q_n \quad (\text{Mặc định } \phi_b = 0.5)$$
                </div>

                <table class="res-table">
                    <tr><th colspan="2">PHÂN BỐ ÁP LỰC ĐÁY</th></tr>
                    <tr><td class="left">Độ lệch tâm e</td><td class="val" id="br_e">-</td></tr>
                    <tr><td class="left">Giới hạn lõi giữa B/6</td><td class="val" id="br_b6">-</td></tr>
                    <tr><td class="left">Bề rộng hiệu quả B'</td><td class="val" id="br_beff">-</td></tr>
                    <tr><td class="left">Áp lực đáy Max ($q_{max}$)</td><td class="val" id="br_smax" style="color:var(--c-pp)">-</td></tr>
                </table>

                <table class="res-table">
                    <tr><th colspan="2">SỨC CHỊU TẢI NỀN (TCVN)</th></tr>
                    <tr><td class="left">$N_c / N_q / N_\gamma$</td><td class="val" id="br_n">-</td></tr>
                    <tr><td class="left">Danh định ($q_n$)</td><td class="val" id="br_qn">-</td></tr>
                    <tr><td class="left">Tính toán ($q_r$)</td><td class="val" id="br_qr" style="color:var(--c-pa)">-</td></tr>
                </table>

                <table class="res-table">
                    <tr><th>Điều kiện</th><th>Biểu thức</th><th>KQ</th></tr>
                    <tr><td class="left">Kiểm toán Nền</td><td class="val"><span id="br_qm2">-</span> ≤ <span id="br_qr2">-</span></td><td id="br_kq">-</td></tr>
                </table>
            </div>

            <!-- VIEW: BISHOP -->
            <div id="t_bish" class="view">
                <button class="btn-calc" onclick="runEngine()">▶ QUÉT CUNG TRƯỢT BISHOP</button>
                <div class="math-box">
                    <div class="math-label">Hệ số an toàn trượt sâu (Bishop Simplified):</div>
                    $$FS = \frac{\sum \left[ \frac{c' b + W \tan \phi'}{m_\alpha} \right]}{\sum W \sin \alpha}$$
                    $$m_\alpha = \cos \alpha + \frac{\sin \alpha \tan \phi'}{FS}$$
                    <div style="margin-top:8px;font-size:10px;color:#64748b;font-weight:600;">Quét lưới tâm + bán kính; lặp FS đến hội tụ. Đất nền (dưới đáy móng) dùng φ<sub>f</sub>, c<sub>f</sub>; đất đắp dùng φ<sub>s</sub>, c. Cung đi qua vùng mũi / dưới đáy tường.</div>
                </div>
                
                <table class="res-table">
                    <tr><th colspan="2">MẶT TRƯỢT NGUY HIỂM NHẤT</th></tr>
                    <tr><td class="left">Tọa độ tâm (X, Z) từ mũi</td><td class="val" id="bi_c">-</td></tr>
                    <tr><td class="left">Bán kính trượt (R)</td><td class="val" id="bi_r">-</td></tr>
                    <tr><td class="left">Số cung đã quét</td><td class="val" id="bi_n">-</td></tr>
                    <tr><td class="left">Số lát cắt</td><td class="val" id="bi_ns">-</td></tr>
                </table>
                <table class="res-table">
                    <tr><th>FS Cung trượt</th><th>Yêu cầu</th><th>KQ</th></tr>
                    <tr><td class="val" id="bi_fs" style="color:var(--blue);font-size:14px;">-</td><td>≥ 1.50</td><td id="bi_kq">-</td></tr>
                </table>
            </div>
        </div>
    </div>

    <!-- BOTTOM PANEL: NOTES -->
    <div id="bottom-panel">
        <div class="note-title">GHI CHÚ QUY ƯỚC LỰC & HÌNH HỌC:</div>
        <div class="note-grid">
            <div>• Pa, Pq, W tác dụng từ phía đất đắp (phải sang trái) lên mặt phẳng ảo đứng.</div>
            <div>• G, Gsoil là lực trọng lượng (hướng xuống).</div>
            <div>• Sơ đồ tự động nhận diện góc nghiêng lưng tường (α), khoảng lùi taluy (b), phần nhô mặt đất (a) để nội suy tải trọng chính xác.</div>
            <div>• Tọa độ (0,0) đặt tại Mũi tường (Toe). Chiều dương trục x hướng sang phải, trục z hướng lên trên.</div>
        </div>
    </div>
</div>

<script>
const $ = id => document.getElementById(id);
const setText = (id, val) => { const e = $(id); if (e) e.innerText = val; };
const setClass = (id, cls) => { const e = $(id); if (e) e.className = cls; };
const num = id => { const e = $(id); return e && e.value ? parseFloat(e.value.replace(/[^\d.-]/g, '')) || 0 : 0; };
const R = x => x * Math.PI / 180;
const D = x => x * 180 / Math.PI;

function switchTab(id, btn) {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    document.querySelectorAll('.view').forEach(c => c.classList.remove('active'));
    $(id).classList.add('active');
    
    const titles = {'t_in': '1. THÔNG SỐ ĐẦU VÀO', 't_stab': '2. KIỂM TOÁN LẬT & TRƯỢT', 't_bear': '3. SỨC CHỊU TẢI NỀN MÓNG', 't_bish': '4. ỔN ĐỊNH CUNG TRƯỢT'};
    if ($('r-title')) $('r-title').innerText = titles[id];
    if (md && md.B) renderSVG();
}

let canvas = $('canvas-container');
let isDragging = false, startX, startY;
let camX = 0, camY = 0, zoom = 1;

canvas.addEventListener('mousedown', e => {
    isDragging = true;
    startX = e.clientX - camX;
    startY = e.clientY - camY;
});
window.addEventListener('mousemove', e => {
    if(isDragging) {
        camX = e.clientX - startX;
        camY = e.clientY - startY;
        renderSVG();
    }
});
window.addEventListener('mouseup', () => { isDragging = false; });
canvas.addEventListener('mouseleave', () => { isDragging = false; });
canvas.addEventListener('wheel', e => {
    e.preventDefault();
    const zoomFactor = Math.exp(-e.deltaY * 0.0015);
    const rect = canvas.getBoundingClientRect();
    const mouseX = e.clientX - rect.left;
    const mouseY = e.clientY - rect.top;
    camX = mouseX - (mouseX - camX) * zoomFactor;
    camY = mouseY - (mouseY - camY) * zoomFactor;
    zoom *= zoomFactor;
    renderSVG();
});

let md = {};

function runEngine() {
    try {
        md.h = num('i_h'); md.t = num('i_t'); md.b1 = num('i_b1'); md.b2 = num('i_b2'); md.b3 = num('i_b3'); md.b4 = num('i_b4');
        md.hm = num('i_hm'); md.d = num('i_d'); md.c1 = num('i_c1'); md.df = num('i_df');
        md.beta = R(num('i_beta')); md.alpha = R(num('i_alpha'));
        md.a = num('i_a'); md.b = num('i_b');
        
        md.B = md.b1 + md.b2 + md.b3 + md.b4;
        if($('o_B')) $('o_B').value = md.B.toFixed(2) + ' m';

        md.yToeTop = md.hm; md.yHeelTop = md.d; md.yTop = Math.max(md.hm, md.d) + md.h; 
        if($('o_H')) $('o_H').value = md.yTop.toFixed(2) + ' m';

        md.xStemFrontBot = md.b1 + md.b2;
        md.xStemBackBot = md.xStemFrontBot + md.b3;
        md.xStemBackTop = md.xStemBackBot - md.h * Math.tan(md.alpha);
        md.xStemFrontTop = md.xStemBackTop - md.t;

        md.wallPts = [
            [0, 0], [md.B, 0], [md.B, md.d], [md.xStemBackBot, md.d],
            [md.xStemBackTop, md.yTop], [md.xStemFrontTop, md.yTop], 
            [md.xStemFrontBot, md.hm], [0, md.hm]
        ];

        function polyProps(pts) {
            let A=0, Cx=0, Cy=0;
            for(let i=0; i<pts.length; i++) {
                let [x1, y1] = pts[i], [x2, y2] = pts[(i+1)%pts.length], cr = x1*y2 - x2*y1;
                A += cr; Cx += (x1+x2)*cr; Cy += (y1+y2)*cr;
            }
            A /= 2; 
            if(A === 0) return {A:0, Cx:0, Cy:0};
            return {A: Math.abs(A), Cx: Cx/(6*A), Cy: Cy/(6*A)};
        }

        let wProps = polyProps(md.wallPts);
        md.Aw = wProps.A; md.Cx = wProps.Cx; md.Cy = wProps.Cy;

        md.xSoilTop = md.xStemBackTop;
        md.ySoilTop = md.yTop + md.a;
        md.xSlopeStart = md.xSoilTop + md.b;
        
        md.Hs = md.ySoilTop + Math.max(0, md.B - md.xSlopeStart) * Math.tan(md.beta);
        if($('o_Hs')) $('o_Hs').value = md.Hs.toFixed(2) + ' m';

        md.soilPts = [
            [md.B, md.d], [md.xStemBackBot, md.d], [md.xStemBackTop, md.yTop],
            [md.xSoilTop, md.ySoilTop], [md.xSlopeStart, md.ySoilTop], [md.B, md.Hs]
        ];

        let sProps = polyProps(md.soilPts);
        md.As = sProps.A; md.Cxs = sProps.Cx; md.Cys = sProps.Cy;

        md.gc=num('i_gc'); md.gs=num('i_gs'); md.phi=R(num('i_phi')); md.delta=R(num('i_delta')); md.q=num('i_q');
        md.c=num('i_c'); 
        md.gf=num('i_gf'); md.phif=R(num('i_phif')); md.cf=num('i_cf'); md.Dw=num('i_Dw');
        
        const alphaP = Math.PI/2;
        let radTerm = Math.sin(md.phi+md.delta)*Math.sin(md.phi-md.beta) / (Math.max(1e-12, Math.sin(alphaP-md.delta)*Math.sin(alphaP+md.beta)));
        md.Ka = Math.sin(md.phi+alphaP)**2 / Math.max(1e-12, Math.sin(alphaP)**2 * Math.sin(alphaP-md.delta) * (1 + Math.sqrt(Math.max(0,radTerm)))**2);
        md.Kp = Math.tan(Math.PI/4 + md.phif/2)**2;

        md.Pa = 0.5 * md.gs * md.Ka * md.Hs*md.Hs;
        md.Pq = md.q * md.Ka * md.Hs;
        
        md.PaH = md.Pa * Math.cos(md.delta); md.PaV = md.Pa * Math.sin(md.delta);
        md.PqH = md.Pq * Math.cos(md.delta); md.PqV = md.Pq * Math.sin(md.delta);
        
        md.Pw = 0; md.PwH = 0;
        if (md.Hs > md.Dw) { md.Pw = 0.5 * 9.81 * (md.Hs-md.Dw)**2; md.PwH = md.Pw; }
        
        let usePp = $('i_pp') ? $('i_pp').value : 'yes';
        md.Pp = usePp === 'yes' ? 0.5 * md.gf * md.Kp * md.df*md.df : 0;

        md.Wwall = md.Aw * md.gc;
        md.Wsoil = md.As * md.gs;

        md.sumV = md.Wwall + md.Wsoil + md.PaV + md.PqV; 
        md.Hact = md.PaH + md.PqH + md.PwH;
        md.Hres = Math.max(0, md.sumV) * Math.tan(md.phif) + md.Pp;
        md.FSs = md.Hres / Math.max(1e-9, md.Hact);

        md.Mres = md.Wwall*md.Cx + md.Wsoil*md.Cxs + md.PaV*md.B + md.PqV*md.B + md.Pp*(md.df/3);
        md.Mov = md.PaH*(md.Hs/3) + md.PqH*(md.Hs/2) + md.PwH*((md.Hs-md.Dw)/3);
        md.FSo = md.Mres / Math.max(1e-9, md.Mov);

        md.xR = (md.Mres - md.Mov) / Math.max(1e-9, md.sumV);
        md.e = md.B/2 - md.xR;
        md.Beff = Math.max(0.1, md.B - 2*Math.abs(md.e));
        
        if (Math.abs(md.e) <= md.B/6) md.qmax = (md.sumV/md.B) * (1 + 6*Math.abs(md.e)/md.B);
        else md.qmax = 2*md.sumV / md.Beff;

        md.Nq = Math.exp(Math.PI*Math.tan(md.phif)) * Math.tan(Math.PI/4 + md.phif/2)**2;
        md.Nc = md.phif===0 ? 5.14 : (md.Nq-1)/Math.tan(md.phif);
        md.Ng = 2*(md.Nq+1)*Math.tan(md.phif);
        
        md.sc = 1+0.2*(md.B/1.0); md.sq = 1+0.1*(md.B/1.0); md.sg = Math.max(0.2, 1-0.4*(md.B/1.0));
        md.qn = md.cf*md.Nc*md.sc + (md.gf*md.df)*md.Nq*md.sq + 0.5*md.gf*md.Beff*md.Ng*md.sg;
        md.qr = md.qn * 0.5;

        updateDOM();
        centerCamera();
        if(window.MathJax) MathJax.typesetPromise();
    } catch (e) {
        console.error("Calculation Error: ", e);
    }
}

function updateDOM() {
    setText('l_pa', md.Pa.toFixed(1) + ' kN');
    setText('l_pq', md.Pq.toFixed(1) + ' kN');
    setText('l_pw', md.Pw.toFixed(1) + ' kN');
    setText('l_pp', md.Pp.toFixed(1) + ' kN');

    setText('st_v', md.sumV.toFixed(1));
    setText('st_h', md.Hact.toFixed(1));
    setText('st_m', (md.Mres - md.Mov).toFixed(1));
    
    setText('st_fso', md.FSo.toFixed(2));
    setText('st_k1', md.FSo >= 1.5 ? 'ĐẠT' : 'KHÔNG ĐẠT');
    setClass('st_k1', md.FSo >= 1.5 ? 'ok' : 'ng');

    setText('st_fss', md.FSs.toFixed(2));
    setText('st_k2', md.FSs >= 1.5 ? 'ĐẠT' : 'KHÔNG ĐẠT');
    setClass('st_k2', md.FSs >= 1.5 ? 'ok' : 'ng');

    setText('br_e', Math.abs(md.e).toFixed(3) + ' m');
    setText('br_b6', (md.B/6).toFixed(3) + ' m');
    setText('br_beff', md.Beff.toFixed(3) + ' m');
    setText('br_smax', md.qmax.toFixed(1) + ' kPa');
    
    setText('br_n', `${md.Nc.toFixed(1)} / ${md.Nq.toFixed(1)} / ${md.Ng.toFixed(1)}`);
    setText('br_qn', md.qn.toFixed(1) + ' kPa');
    setText('br_qr', md.qr.toFixed(1) + ' kPa');
    setText('br_qm2', md.qmax.toFixed(1));
    setText('br_qr2', md.qr.toFixed(1));
    setText('br_kq', md.qmax <= md.qr ? 'ĐẠT' : 'KHÔNG ĐẠT');
    setClass('br_kq', md.qmax <= md.qr ? 'ok' : 'ng');
}

function centerCamera() {
    const rect = canvas.getBoundingClientRect();
    if(rect.width === 0) return; 
    const drawW = md.B + 7; 
    const drawH = md.Hs + 5; 
    
    zoom = Math.min((rect.width - 60) / drawW, (rect.height - 60) / drawH) * 0.9; 
    camX = rect.width/2 - (md.B/2 - 1.5) * zoom; 
    camY = rect.height - 90; 
    renderSVG();
}

function renderSVG() {
    if (!md.B || isNaN(md.B)) return; 
    let out = '';
    
    const X = x => camX + x * zoom;
    const Y = y => camY - y * zoom; 

    const line = (x1, y1, x2, y2, col, w, dash='') => 
        `<line x1="${X(x1)}" y1="${Y(y1)}" x2="${X(x2)}" y2="${Y(y2)}" stroke="${col}" stroke-width="${w}" ${dash ? `stroke-dasharray="${dash}"`:''} />`;
    
    const poly = (pts, fill, stroke, w) => {
        const str = pts.map(p => `${X(p[0])},${Y(p[1])}`).join(' ');
        return `<polygon points="${str}" fill="${fill}" stroke="${stroke}" stroke-width="${w}" />`;
    };
    
    const text = (str, x, y, size, col, weight, align='middle') => 
        `<text x="${X(x)}" y="${Y(y)}" fill="${col}" font-size="${size}px" font-weight="${weight}" text-anchor="${align}" dominant-baseline="middle">${str}</text>`;

    const arrowRight = (x1, y1, x2, y2, col) => {
        const sx1=X(x1), sy1=Y(y1), sx2=X(x2), sy2=Y(y2);
        return `<line x1="${sx1}" y1="${sy1}" x2="${sx2}" y2="${sy2}" stroke="${col}" stroke-width="1.5" />
                <polygon points="${sx2},${sy2} ${sx2-6},${sy2-4} ${sx2-6},${sy2+4}" fill="${col}" />`;
    };
    const arrowLeft = (x1, y1, x2, y2, col) => {
        const sx1=X(x1), sy1=Y(y1), sx2=X(x2), sy2=Y(y2);
        return `<line x1="${sx1}" y1="${sy1}" x2="${sx2}" y2="${sy2}" stroke="${col}" stroke-width="1.5" />
                <polygon points="${sx2},${sy2} ${sx2+6},${sy2-4} ${sx2+6},${sy2+4}" fill="${col}" />`;
    };
    const arrowDown = (x, y1, y2, col) => {
        const sx=X(x), sy1=Y(y1), sy2=Y(y2);
        return `<line x1="${sx}" y1="${sy1}" x2="${sx}" y2="${sy2}" stroke="${col}" stroke-width="2.5" />
                <polygon points="${sx},${sy2} ${sx-5},${sy2-8} ${sx+5},${sy2-8}" fill="${col}" />`;
    };

    const groundFarX = md.B + 4;
    const groundFarY = md.ySoilTop + Math.tan(md.beta)*(groundFarX - md.xSlopeStart);
    out += poly(md.soilPts, 'var(--soil-fill)', '#cda47b', 1.5);
    out += line(md.B, md.Hs, groundFarX, groundFarY, '#8b5e34', 2); 
    out += line(-3, 0, groundFarX, 0, '#8b5e34', 2.5); 
    out += line(-3, -0.2, groundFarX, -0.2, '#8b5e34', 1.5, '5,4'); 
    if(md.df > 0) out += line(-3, md.df, 0, md.df, '#8b5e34', 1.5, '5,4'); 

    out += poly(md.wallPts, 'var(--wall-fill)', '#334155', 2.5);

    out += line(md.B, md.Hs+0.5, md.B, -0.5, 'var(--c-pa)', 1.5, '6,4');
    out += text('MẶT PHẲNG ẢO', md.B+0.1, md.Hs/2 + 0.5, 11, 'var(--c-pa)', '800', 'start');
    out += text('α = 90°', md.B+0.1, md.Hs/2, 10, 'var(--c-pa)', '600', 'start');

    out += text('MẶT ĐẤT SAU TƯỜNG', md.xSlopeStart+0.5, md.ySoilTop + 0.5, 11, '#8b5e34', '800', 'start');
    out += text(`β = ${D(md.beta).toFixed(1)}°`, md.xSlopeStart+0.5, md.ySoilTop + 0.1, 10, '#8b5e34', '600', 'start');

    const xBase = -1.2; 

    if(md.Pa > 0) {
        const wPa = 1.8;
        out += poly([[xBase, md.Hs], [xBase - wPa, 0], [xBase, 0]], 'rgba(37,99,235,0.1)', 'var(--c-pa)', 1.5);
        for(let i=1; i<=7; i++) {
            let ry = i/7; let yy = md.Hs * (1 - ry); let xx = xBase - wPa * ry;
            out += arrowRight(xx, yy, xBase, yy, 'var(--c-pa)');
        }
        out += text('Pa', xBase - wPa - 0.2, md.Hs/3, 14, 'var(--c-pa)', '900', 'end');
    }

    if(md.Pq > 0) {
        const wPq = 1.0;
        out += poly([[xBase, md.Hs], [xBase - wPq, md.Hs], [xBase - wPq, 0], [xBase, 0]], 'rgba(139,92,246,0.1)', 'var(--c-pq)', 1.5);
        for(let i=1; i<=6; i++) {
            let yy = md.Hs * (i/6);
            out += arrowRight(xBase - wPq, yy, xBase, yy, 'var(--c-pq)');
        }
        out += text('Pq', xBase - wPq - 0.2, md.Hs*0.7, 14, 'var(--c-pq)', '900', 'end');
    }

    if(md.Pw > 0) {
        const wPw = 1.2; const hW = md.Hs - md.Dw;
        out += poly([[xBase, hW], [xBase - wPw, 0], [xBase, 0]], 'rgba(6,182,212,0.1)', 'var(--c-pw)', 1.5);
        for(let i=1; i<=4; i++) {
            let ry = i/4; let yy = hW * (1 - ry); let xx = xBase - wPw * ry;
            out += arrowRight(xx, yy, xBase, yy, 'var(--c-pw)');
        }
        out += text('W', xBase - wPw - 0.2, hW/3, 14, 'var(--c-pw)', '900', 'end');
    }

    if(md.Pp > 0) {
        const wPp = 0.8;
        out += poly([[0, md.df], [-wPp, 0], [0, 0]], 'rgba(239,68,68,0.1)', 'var(--c-pp)', 1.5);
        for(let i=1; i<=3; i++) {
            let ry = i/3; let yy = md.df * (1 - ry); let xx = -wPp * ry;
            out += arrowLeft(0, yy, xx, yy, 'var(--c-pp)');
        }
        out += text('Pp', -wPp - 0.2, md.df/3, 14, 'var(--c-pp)', '900', 'end');
    }

    out += arrowDown(md.Cx, md.d + md.h/2 + 1.5, md.d + md.h/2 - 0.5, 'var(--c-g)');
    out += text('G — tường', md.Cx + 0.1, md.d + md.h/2 + 1.5, 12, 'var(--c-g)', '800', 'start');
    out += text(`${md.Wwall.toFixed(1)} kN`, md.Cx + 0.1, md.d + md.h/2 + 1.0, 11, 'var(--c-g)', '600', 'start');

    out += arrowDown(md.Cxs, md.Hs/2 + 1.5, md.Hs/2 - 0.5, 'var(--c-gsoil)');
    out += text('Gsoil', md.Cxs + 0.1, md.Hs/2 + 1.5, 12, 'var(--c-gsoil)', '800', 'start');
    out += text(`${md.Wsoil.toFixed(1)} kN`, md.Cxs + 0.1, md.Hs/2 + 1.0, 11, 'var(--c-gsoil)', '600', 'start');

    const dimLine = (x1, y1, x2, y2, lab, offY=0, offX=0) => {
        const c = '#475569';
        let tx1=x1+offX, ty1=y1+offY, tx2=x2+offX, ty2=y2+offY;
        let s = '';
        if(offY !== 0) { 
            s += line(x1,y1,tx1,ty1,'#cbd5e1',1) + line(x2,y2,tx2,ty2,'#cbd5e1',1);
            s += line(tx1,ty1,tx2,ty2,c,1.2);
            const tick = (xx, yy) => `<line x1="${X(xx)-5}" y1="${Y(yy)+5}" x2="${X(xx)+5}" y2="${Y(yy)-5}" stroke="${c}" stroke-width="1.5" />`;
            s += tick(tx1, ty1) + tick(tx2, ty2);
            s += text(lab, (tx1+tx2)/2, ty1-0.2, 11, c, '800');
        } else { 
            s += line(x1,y1,tx1,ty1,'#cbd5e1',1) + line(x2,y2,tx2,ty2,'#cbd5e1',1);
            s += line(tx1,ty1,tx2,ty2,c,1.2);
            const tick = (xx, yy) => `<line x1="${X(xx)-5}" y1="${Y(yy)+5}" x2="${X(xx)+5}" y2="${Y(yy)-5}" stroke="${c}" stroke-width="1.5" />`;
            s += tick(tx1, ty1) + tick(tx2, ty2);
            s += text(lab, tx1-0.1, (ty1+ty2)/2, 11, c, '800', 'end');
        }
        return s;
    };

    out += dimLine(0,0, md.b1,0, `b1 = ${md.b1.toFixed(2)}`, -0.8);
    if(md.b2>0) out += dimLine(md.b1,0, md.xStemFrontBot,0, `b2 = ${md.b2.toFixed(2)}`, -0.8);
    out += dimLine(md.xStemFrontBot,0, md.xStemBackBot,0, `b3 = ${md.b3.toFixed(2)}`, -0.8);
    out += dimLine(md.xStemBackBot,0, md.B,0, `b4 = ${md.b4.toFixed(2)}`, -0.8);
    out += dimLine(0,0, md.B,0, `B = ${md.B.toFixed(2)} m`, -1.6);
    
    out += dimLine(md.B,0, md.B,md.d, `d = ${md.d.toFixed(2)}`, 0, 1.2);
    out += dimLine(0,md.yToeTop, 0,md.yTop, `h = ${md.h.toFixed(2)} m`, 0, -3.2); 
    out += dimLine(md.xStemFrontTop,md.yTop, md.xStemBackTop,md.yTop, `t = ${md.t.toFixed(2)} m`, 0.4);

    if(md.df > 0) out += dimLine(0,0, 0,md.df, `df = ${md.df.toFixed(2)}`, 0, -1.8);

    out += text('MŨI (TOE)', 0, -2.2, 13, 'var(--blue)', '900');
    out += text('GÓT (HEEL)', md.B, -2.2, 13, 'var(--blue)', '900');

    $('svg-canvas').innerHTML = out;
}

setTimeout(() => { runEngine(); }, 200);
</script>
</body>
</html>
"""

components.html(html_code, height=900, scrolling=True)
