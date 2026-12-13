# Ảnh thật cho giáo trình Mô Phỏng Nha Khoa (12/2026) – chỉ nguồn mở/không bản quyền, tải bằng trình duyệt trên laptop chủ dự án.
#   python3 -I photos.py <thư mục ảnh gốc>   -> photo/<tên>.jpg (≤ 1100 px)
# Dùng trong spec: <!--@photo tên Chú thích-->
import os, sys, io
NIDCR = 'NIDCR/NIH – Detecting Oral Cancer, 2020, không giữ bản quyền'  # ảnh khám: J. Konzelman; ảnh tổn thương: J.J. Pindborg
NIDCR_SRC = 'MPNK_NIDCR_Detecting_Oral_Cancer.pdf'
# tên: (nguồn, ảnh thứ k trong PDF NIDCR hoặc tên file, ghi công)
P = {
    'nidcr-face':     (NIDCR_SRC, 15, NIDCR), 'nidcr-lips': (NIDCR_SRC, 18, NIDCR),
    'nidcr-lab-up':   (NIDCR_SRC, 17, NIDCR), 'nidcr-lab-low': (NIDCR_SRC, 16, NIDCR),
    'nidcr-buc-r':    (NIDCR_SRC, 7, NIDCR), 'nidcr-buc-l': (NIDCR_SRC, 5, NIDCR),
    'nidcr-ging':     (NIDCR_SRC, 8, NIDCR), 'nidcr-tongue-d': (NIDCR_SRC, 9, NIDCR),
    'nidcr-tongue-m': (NIDCR_SRC, 11, NIDCR), 'nidcr-tongue-l': (NIDCR_SRC, 6, NIDCR),
    'nidcr-tongue-v': (NIDCR_SRC, 10, NIDCR), 'nidcr-floor': (NIDCR_SRC, 3, NIDCR),
    'nidcr-palate':   (NIDCR_SRC, 4, NIDCR), 'nidcr-oroph': (NIDCR_SRC, 19, NIDCR),
    'nidcr-palp':     (NIDCR_SRC, 2, NIDCR),
    'nidcr-les-nod':  (NIDCR_SRC, 1, NIDCR), 'nidcr-les-buc': (NIDCR_SRC, 12, NIDCR),
    'nidcr-les-2':    (NIDCR_SRC, 13, NIDCR), 'nidcr-les-floor': (NIDCR_SRC, 14, NIDCR),
    'wc-tray':   ('MPNK_Zahnarztbesteck.jpg', 0, 'KarleHorn, Wikimedia Commons, CC BY 3.0'),
    'wc-explorer': ('MPNK_Dental_explorer_and_periodontal_probe.jpg', 0, 'Coronation Dental Specialty Group, Wikimedia Commons, CC BY-SA 3.0'),
    'wc-probe':  ('MPNK_Periodontal_probe_01.jpg', 0, 'AfroBrazilian, Wikimedia Commons, CC BY-SA 3.0'),
    'wc-cold':   ('MPNK_Cold_test_with_ethyl_chloride.jpg', 0, 'Coronation Dental Specialty Group, Wikimedia Commons, CC BY-SA 3.0'),
    'wc-ept':    ('MPNK_Electric-pulp-testing.gif', 0, 'Coronation Dental Specialty Group, Wikimedia Commons, CC BY-SA 3.0'),
    'wc-tmj':    ('MPNK_Palpacion_de_CAT.jpg', 0, 'Jose Larena, Wikimedia Commons, CC BY-SA 4.0'),
    'wc-pigm':   ('MPNK_Hyperpigmentation_of_the_gum.jpg', 0, 'Shaimaa Abdellatif, Wikimedia Commons, CC BY-SA 4.0'),
    # đợt 2 (13/12/2026): 30 ảnh Wikimedia Commons, tải gói MPNK2_anh_kham.zip giải nén ở <thư mục gốc>/../wc2
    'wc2-fordyce': ('../wc2/fordyce.jpg', 0, 'Superdisk, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-aphtha': ('../wc2/aphtha.jpg', 0, 'Farhan 9909, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-herpes': ('../wc2/herpes.jpg', 0, 'Metju12, Wikimedia Commons, công cộng'),
    'wc2-toruspal': ('../wc2/toruspal.jpg', 0, 'Kozlovsk, Wikimedia Commons, CC BY-SA 3.0'),
    'wc2-fissured': ('../wc2/fissured.jpg', 0, 'Laila, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-geo': ('../wc2/geo.jpg', 0, 'Dimitrios Malamos, Wikimedia Commons, CC BY 4.0'),
    'wc2-hairy': ('../wc2/hairy.jpg', 0, 'Com4, Wikimedia Commons, công cộng'),
    'wc2-candida': ('../wc2/candida.jpg', 0, 'James Heilman, MD, Wikimedia Commons, CC BY-SA 3.0'),
    'wc2-thrush': ('../wc2/thrush.jpg', 0, 'CDC/PHIL, Wikimedia Commons, công cộng'),
    'wc2-ranula': ('../wc2/ranula.jpg', 0, 'Dikkisherpa5, Wikimedia Commons, CC0'),
    'wc2-torusmand': ('../wc2/torusmand.jpg', 0, 'Dozenist, Wikimedia Commons, CC BY-SA 3.0'),
    'wc2-gingivitis': ('../wc2/gingivitis.jpg', 0, 'Roquex, Wikimedia Commons, CC0'),
    'wc2-perio': ('../wc2/perio.jpg', 0, 'Teixeira và cộng sự, Wikimedia Commons, CC BY 4.0'),
    'wc2-calculus': ('../wc2/calculus.jpg', 0, 'DRosenbach, Wikimedia Commons, công cộng'),
    'wc2-calculus2': ('../wc2/calculus2.jpg', 0, 'JonathanPulse, Wikimedia Commons, CC0'),
    'wc2-recession': ('../wc2/recession.jpg', 0, 'Bin im Garten, Wikimedia Commons, CC BY 4.0'),
    'wc2-caries': ('../wc2/caries.jpg', 0, 'Dr. Yogesh, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-fluorosis': ('../wc2/fluorosis.jpg', 0, 'Shaimaa Abdellatif, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-cl2d2': ('../wc2/cl2d2.jpg', 0, 'Challiyan, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-cl3': ('../wc2/cl3.jpg', 0, 'Challiyan, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-openbite': ('../wc2/openbite.jpg', 0, 'Challiyan, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-leuko': ('../wc2/leuko.jpg', 0, 'Wikimedia Commons, công cộng'),
    'wc2-lichen': ('../wc2/lichen.jpg', 0, 'Syed Wali Peeran, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-lichenero': ('../wc2/lichenero.jpg', 0, 'Syed Wali Peeran, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-scc': ('../wc2/scc.jpg', 0, 'Dikkisherpa5, Wikimedia Commons, CC0'),
    'wc2-erythroleuko': ('../wc2/erythroleuko.jpg', 0, 'NIDCR/NIH, Wikimedia Commons, công cộng'),
    'wc2-cl1': ('../wc2/cl1.jpg', 0, 'Challiyan, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-stensen': ('../wc2/stensen.jpg', 0, 'Vera992, Wikimedia Commons, CC BY-SA 3.0'),
    'wc2-disclose': ('../wc2/disclose.jpg', 0, 'Ajeverett, Wikimedia Commons, CC BY-SA 4.0'),
    'wc2-mirror': ('../wc2/mirror.jpg', 0, 'Jameswasswa, Wikimedia Commons, CC BY-SA 4.0'),
}

if __name__ == '__main__':
    from PIL import Image
    src = sys.argv[1]; out = os.path.dirname(os.path.abspath(__file__)) + '/photo'; os.makedirs(out, exist_ok=True)
    pdf = None
    for name, (f, k, _) in P.items():
        if k:
            import fitz
            pdf = pdf or fitz.open(f'{src}/{f}'); x = pdf[0].get_images(full=True)[k - 1][0]
            im = Image.open(io.BytesIO(pdf.extract_image(x)['image']))
        else:
            im = Image.open(f'{src}/{f}')
        im = im.convert('RGB'); im.thumbnail((1100, 1100)); im.save(f"{out}/{name}.jpg", quality=80)
        print(name, im.size)
