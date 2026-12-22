#!/bin/bash
# ./xemnhieu.sh t02m t03m ... : mỗi câu một ảnh /tmp/x_<tên>.png
for t in "$@"; do echo "== $t"; python3 thu3.py $t 0.66 && mv /tmp/thu.png /tmp/x_$t.png; done
