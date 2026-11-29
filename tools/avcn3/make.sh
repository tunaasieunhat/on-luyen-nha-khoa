#!/bin/sh
# Dựng lại toàn bộ AVCN3: dữ liệu bài + câu hỏi + PDF. Chạy: sh make.sh
set -e
D=$(cd "$(dirname "$0")" && pwd); PW=${PW:-/home/claude/work261}
python3 -I "$D/build.py"
python3 -I "$D/pdf.py" html
(cd "$PW" && node "$D/cover/cover-shot.js" && node "$D/../v261-avcn2/print261.js" "$D/out/print/jobs.json")
python3 -c "from PIL import Image; Image.open('$D/out/print/cover2x.png').convert('RGB').save('$D/out/print/cover.jpg', quality=88)"
python3 -I "$D/pdf.py" prep
(cd "$PW" && node "$D/../v261-avcn2/print261.js" "$D/out/print/jobs2.json")
python3 -I "$D/pdf.py" book
