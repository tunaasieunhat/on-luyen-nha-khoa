# Khóa app để bảo trì: chèn màn hình thông báo phủ toàn bộ app (không đóng được).
# python3 -I lock.py on  <file.html>...   -> bật khóa (chạy lại vẫn ra cùng kết quả)
# python3 -I lock.py off <file.html>...   -> gỡ khóa
import sys, re
mode, files = sys.argv[1], sys.argv[2:]
BLOCK = '''<!-- @@LOCK -->
<style>
#app-lock{position:fixed;inset:0;z-index:2147483647;display:flex;align-items:center;justify-content:center;padding:24px max(16px,env(safe-area-inset-right)) 24px max(16px,env(safe-area-inset-left));
 background:rgba(11,84,76,.94);font-family:"Be Vietnam Pro","Segoe UI",system-ui,sans-serif;color:#1E2A30;overflow:auto}
#app-lock *{font-family:"Be Vietnam Pro","Segoe UI",Roboto,Arial,sans-serif!important;text-transform:none;box-sizing:border-box}
#app-lock .lk{max-width:520px;width:100%;background:#FFFDF7;border:2px solid #0B544C;border-radius:20px;box-shadow:0 6px 0 #073b35;padding:26px 24px 22px;margin:auto}
#app-lock .tag{display:inline-block;background:#FFD66B;color:#5A4000;font-weight:800;font-size:12px;letter-spacing:.06em;padding:5px 12px;border-radius:999px;border:1.5px solid #0B544C}
#app-lock h2{margin:14px 0 12px;font-size:24px;line-height:1.2;color:#0B544C;letter-spacing:.02em}
#app-lock p{margin:0 0 12px;font-size:16px;line-height:1.6}
#app-lock .when{background:#EAF5F2;border-left:4px solid #3F8C83;border-radius:10px;padding:10px 12px;font-weight:700}
#app-lock .sign{margin:16px 0 0;text-align:right;font-weight:700}
#app-lock .sign small{display:block;font-weight:500;color:#4F6D69;font-size:13px}
</style>
<div id="app-lock" role="alertdialog" aria-modal="true" aria-labelledby="app-lock-t">
 <div class="lk">
  <span class="tag">TẠM NGƯNG ĐỂ NÂNG CẤP</span>
  <h2 id="app-lock-t">THÔNG BÁO CHÍNH THỨC</h2>
  <p>Chào mọi người, mình là <b>Tunaa</b> – Quản trị Ôn Luyện Nha Khoa.</p>
  <p>Mình xin đưa ra thông báo về việc <b>tạm ngưng app và nâng cấp lại toàn diện</b>. Hiện tại app đang gặp tình trạng không nhất quán trong khâu nội dung và xuất bản, nên đợt cập nhật này như là một cuộc đại tu toàn bộ.</p>
  <p class="when">App sẽ khóa trong ngày 1/12 đến 2/12 (có thể sớm hoặc muộn hơn).</p>
  <p>Xin thông cảm cho chúng tôi.</p>
  <p class="sign">Kính gửi<small>Tunaa – Quản trị Ôn Luyện Nha Khoa</small></p>
 </div>
</div>
<script>/* @@LOCK-JS */(function(){var b=function(e){var l=document.getElementById('app-lock');if(l&&!l.contains(e.target)){e.stopPropagation();e.preventDefault();}};
['click','keydown','touchstart','pointerdown'].forEach(function(t){document.addEventListener(t,b,true);});
try{document.documentElement.style.overflow='hidden';}catch(e){}})();</script>
<!-- @@LOCK-END -->
'''
for F in files:
    s = open(F, encoding='utf8').read()
    s = re.sub(r'<!-- @@LOCK -->.*?<!-- @@LOCK-END -->\n', '', s, flags=re.S)
    if mode == 'on':
        anchor = '<body>' if s.count('<body>') == 1 else '<div id="app">'
        assert s.count(anchor) == 1, F
        s = s.replace(anchor, (anchor + '\n' + BLOCK) if anchor == '<body>' else (BLOCK + anchor), 1)
    open(F, 'w', encoding='utf8').write(s); print(F, mode, s.count('@@LOCK -->'))
