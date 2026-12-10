# -*- coding: utf-8 -*-
import os
import json
import time
import shutil
import zipfile
import subprocess
import urllib.request

ROOT = r"E:\Bài giảng elearning\b7cn8"
IMG_DIR = os.path.join(ROOT, "assets", "img")
AUD_DIR = os.path.join(ROOT, "assets", "audio")
PHIEU_DST = os.path.join(ROOT, "phieu-tuong-tac")
PHIEU_SRC = r"E:\csdl đồng Nai\Phieu_tuong_tac\Bai_07_Truyen_va_bien_doi_chuyen_dong"
PPTX_PATH = r"E:\csdl đồng Nai\Bai_giang_tuan_14_CN8_Audio\b7_truyen_va_bien_doi_chuyen_dong_audio_v8.pptx"

os.makedirs(IMG_DIR, exist_ok=True)
os.makedirs(AUD_DIR, exist_ok=True)

# 1. Copy Phiếu học tập tương tác nguyên vẹn (giữ nguyên assets & credits.json)
if os.path.exists(PHIEU_DST):
    shutil.rmtree(PHIEU_DST)
os.makedirs(PHIEU_DST, exist_ok=True)
shutil.copy2(
    os.path.join(PHIEU_SRC, "Phieu_tuong_tac_Bai7_CN8_16x9.html"),
    os.path.join(PHIEU_DST, "Phieu_tuong_tac_Bai7_CN8_16x9.html"),
)
shutil.copytree(
    os.path.join(PHIEU_SRC, "assets"),
    os.path.join(PHIEU_DST, "assets"),
)
print("[OK] Copied Phieu_tuong_tac_Bai7_CN8_16x9.html + assets/")

# 2. Extract and optimize images from PPTX (using ffmpeg if > 350KB)
IMAGE_MAP = {
    "image2.png": ("xe_dap.jpg", True),
    "image9.png": ("h7_2_dai.png", False),
    "image12.png": ("ud_may_khau.jpg", True),
    "image13.png": ("ud_dai_truyen.jpg", True),
    "image14.png": ("ud_o_to_dai.jpg", True),
    "image15.png": ("ud_may_keo.jpg", True),
    "image19.png": ("h7_3_an_khop.png", False),
    "image21.png": ("h7_3b_xich.png", False),
    "image28.jpg": ("ud_dong_ho.jpg", True),
    "image29.png": ("ud_hop_so_xe_may.png", False),
    "image30.png": ("ud_xich_xe_may.jpg", True),
    "image34.png": ("h7_4_tay_quay_con_truot.png", False),
    "image36.png": ("h7_4_xi_lanh.png", False),
    "image46.png": ("h7_5a_tay_quay_thanh_lac.png", False),
    "image47.png": ("h7_5_may_khau.png", False),
    "image49.png": ("thuc_hanh_a_b.png", False),
    "image50.png": ("thuc_hanh_c.png", False),
}

with zipfile.ZipFile(PPTX_PATH, "r") as z:
    for src_name, (dst_name, to_jpg) in IMAGE_MAP.items():
        raw_path = os.path.join(IMG_DIR, "_raw_" + src_name)
        dst_path = os.path.join(IMG_DIR, dst_name)
        with open(raw_path, "wb") as f:
            f.write(z.read("ppt/media/" + src_name))
        if to_jpg or os.path.getsize(raw_path) > 350_000:
            vf = "scale='min(1100,iw)':-2"
            if dst_name.endswith(".jpg"):
                cmd = ["ffmpeg", "-y", "-i", raw_path, "-vf", vf, "-q:v", "4", dst_path]
            else:
                cmd = ["ffmpeg", "-y", "-i", raw_path, "-vf", vf, dst_path]
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            os.remove(raw_path)
        else:
            shutil.move(raw_path, dst_path)
        print(f"  [IMG] {dst_name}: {os.path.getsize(dst_path):,} bytes")

# Also copy lightweight Wikimedia photos from Phieu for extra context (e.g. maykhoan, gatnuoc, quat)
for fn in ["maykhoan.jpg", "gatnuoc.jpg", "quat.jpg"]:
    shutil.copy2(os.path.join(PHIEU_SRC, "assets", fn), os.path.join(IMG_DIR, fn))
shutil.copy2(os.path.join(PHIEU_SRC, "assets", "credits.json"), os.path.join(IMG_DIR, "credits.json"))
print("[OK] Copied extra Wikimedia photos & credits.json")

# 3. Generate 17 TTS clips via CIT Voice Studio (sequentially!)
API_URL = "http://127.0.0.1:8001/api/tts/generate"
VOICE_ID = "Trúc Ly"

CLIPS = [
    ("s01", "Chào mừng các em đến với Bài 7: Truyền và biến đổi chuyển động, môn Công nghệ lớp 8. [nghỉ 0.35s] Hãy bấm Bắt đầu hành trình để cùng khám phá những cơ cấu cơ khí thú vị quanh mình nhé!"),
    ("s02", "Quan sát chiếc xe đạp quen thuộc. [nghỉ 0.35s] Khi ta đạp bàn đạp ở giữa xe, chuyển động quay làm sao truyền tới bánh sau? [nghỉ 0.35s] Em hãy trả lời hai câu khởi động bên trái để khám phá nhé!"),
    ("s03", "Trong máy móc, các bộ phận thường đặt xa nhau và quay với tốc độ khác nhau. [nghỉ 0.35s] Truyền chuyển động giúp nối kết và biến đổi tốc độ qua hai nhóm chính: truyền động ma sát và truyền động ăn khớp."),
    ("s04", "Đây là bộ truyền động đai thuộc nhóm truyền động ma sát. [nghỉ 0.35s] Dây đai mắc thẳng giúp hai bánh quay cùng chiều, còn mắc chéo sẽ làm hai bánh quay ngược chiều. [nghỉ 0.35s] Em hãy gọi tên đúng ba vị trí trên sơ đồ nhé!"),
    ("s05", "Với bộ truyền động đai, tỉ số truyền i bằng n 1 chia n 2 và bằng D 2 chia D 1. [nghỉ 0.35s] Đường kính và tốc độ quay tỉ lệ nghịch với nhau. [nghỉ 0.35s] Hãy kéo thanh trượt ở phòng thí nghiệm ảo để quan sát sự thay đổi và trả lời câu luyện tập!"),
    ("s06", "Nhờ truyền động êm và trục đặt xa nhau, bộ truyền động đai xuất hiện rất nhiều trong máy khâu, máy khoan bàn, máy tiện và động cơ ô tô. [nghỉ 0.35s] Dây đai thường làm từ da thuộc, vải dệt nhiều lớp hoặc cao su."),
    ("s07", "Sang nhóm truyền động ăn khớp gồm truyền động bánh răng và truyền động xích. [nghỉ 0.35s] Chú ý một điểm rất dễ nhầm: hai bánh răng ăn khớp ngoài quay ngược chiều nhau, còn hai đĩa xích quay cùng chiều nhau."),
    ("s08", "Tỉ số truyền ăn khớp có công thức i bằng n 1 chia n 2 và bằng Z 2 chia Z 1, với Z 2 là số răng của bánh bị dẫn hoặc đĩa bị dẫn. [nghỉ 0.35s] Hãy thử ngay ví dụ xe đạp có đĩa 50 răng và líp 20 răng để xem tỉ số truyền bằng 0 phẩy 4 nhé!"),
    ("s09", "Sang phần hai: cơ cấu biến đổi chuyển động. [nghỉ 0.35s] Ở cơ cấu tay quay con trượt, khi tay quay quay tròn quanh trục, thanh truyền dẫn con trượt chạy tịnh tiến qua lại. [nghỉ 0.35s] Em hãy nhận biết các bộ phận trên sơ đồ bên cạnh!"),
    ("s10", "Còn cơ cấu tay quay thanh lắc dùng bốn khâu nối bằng khớp quay để biến chuyển động quay thành chuyển động lắc qua lại. [nghỉ 0.35s] Trên máy khâu đạp chân, bàn đạp chính là thanh lắc, còn vô lăng dẫn là tay quay đấy!"),
    ("s11", "Ở phần thực hành, các em thực hiện ba bước: đo đường kính hoặc đếm số răng, lắp ráp bộ mô hình rồi kiểm tra tỉ số truyền. [nghỉ 0.35s] Hãy nhập số liệu vào bảng bên dưới để tự tính và kiểm tra kết quả ngay nhé!"),
    ("s12", "Bây giờ hãy ghép năm thẻ vào đúng hai nhóm truyền và biến đổi chuyển động. [nghỉ 0.35s] Sau đó, em bấm nút mở Phiếu học tập tương tác 16 chia 9 để hoàn thành bài chấm tự động thang điểm 10 và gửi ảnh phiếu điểm cho thầy!"),
    ("s13", "Để mở rộng kiến thức, em có thể bấm xem video minh hoạ năm cơ cấu biến đổi chuyển động. [nghỉ 0.35s] Đừng quên tự đánh giá bốn mục tiêu cuối bài và chuẩn bị trước Bài 8: Gia công cơ khí bằng tay nhé. Tạm biệt các em!"),
    ("ok1", "Chính xác! Rất tốt!"),
    ("ok2", "Tuyệt vời, em nắm bài rất chắc!"),
    ("bad1", "Chưa đúng rồi, em quan sát kĩ lại nhé!"),
    ("bad2", "Gần đúng rồi, thử lại một lần nữa nào!"),
]

print(f"\n=== Generating {len(CLIPS)} TTS clips (voice={VOICE_ID}) ===")
for idx, (cid, text) in enumerate(CLIPS, 1):
    out_mp3 = os.path.join(AUD_DIR, f"{cid}.mp3")
    if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1000:
        print(f"  [{idx}/{len(CLIPS)}] SKIP {cid}.mp3")
        continue
    payload = json.dumps({
        "text": text,
        "voice_id": VOICE_ID,
        "speed": 0.95,
        "temperature": 0.7,
        "format": "mp3",
    }, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(API_URL, data=payload, headers={"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=90) as resp:
        data = resp.read()
        with open(out_mp3, "wb") as f:
            f.write(data)
    print(f"  [{idx}/{len(CLIPS)}] OK {cid}.mp3 ({len(data):,} bytes, {time.time()-t0:.1f}s)")

print("ALL ASSETS & AUDIO READY!")
