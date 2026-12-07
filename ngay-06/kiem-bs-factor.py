#!/usr/bin/env python3
"""Rà phần BSFactor và chạy lại kiểm tra nhóm, không sửa bài nộp.

Các script gốc sinh lại báo cáo trong ket-qua/. Mã thoát bao gồm lỗi phần nhóm.
"""
import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from _chung import la_custodian


def main():
    failures = []
    with (ROOT / 'ngay-06/rui-ro.csv').open(encoding='utf-8', newline='') as f:
        risks = list(csv.DictReader(f))
    required = {'QUYET_DINH_TU_DONG', 'THU_THUA', 'SAI_MUC_DICH', 'KHONG_MINH_BACH'}
    if not required <= {r['loai'] for r in risks}:
        failures.append('Thiếu loại rủi ro thuộc phần BSFactor.')
    for row in risks:
        if not row['owner'].strip() or la_custodian(row['owner']):
            failures.append(f"{row['ma']}: owner thiếu hoặc là custodian.")
    dpia = (ROOT / 'ngay-06/dpia.md').read_text(encoding='utf-8')
    section = dpia.split('## 5 · Quyền của tài xế', 1)[1].split('\n## 6', 1)[0]
    if '…' in section or not re.search(r'72\s*giờ', section):
        failures.append('Mục 5 còn ô mẫu hoặc thiếu mốc 72 giờ.')
    charter = (ROOT / 'capstone/van-hanh/charter-v0.md').read_text(encoding='utf-8')
    privacy = charter.split('## Bảo vệ dữ liệu cá nhân', 1)[1]
    if len(re.findall(r'^- ', privacy, re.M)) != 7:
        failures.append('Charter cần đúng 7 ý bảo vệ dữ liệu cá nhân.')
    if re.search(r'…|Điền ở Ngày|<\.\.\.>', privacy):
        failures.append('Mục bảo vệ dữ liệu cá nhân còn ô mẫu.')
    for name in ('ban-do-muc-dich.csv', 'dpia.md', 'khai-quat.json'):
        if f'../../ngay-06/{name}' not in privacy or not (ROOT / 'ngay-06' / name).is_file():
            failures.append(f'Charter thiếu liên kết hợp lệ tới {name}.')
    print('Phần BSFactor: ' + ('; '.join(failures) if failures else 'đủ bốn loại rủi ro, owner, mục 5 và 7 ý Charter.'))
    failed = bool(failures)
    commands = [
        ['scripts/kiem_co_so.py'], ['scripts/kiem_dong_y.py'],
        ['scripts/kiem_an_danh.py'],
        ['scripts/kiem_yeu_cau.py', '--chi-tiet', 'Y02'],
        ['scripts/kiem_dpia.py'],
    ]
    for args in commands:
        print('\n$ python3 ' + ' '.join(args), flush=True)
        result = subprocess.run([sys.executable, *args], cwd=ROOT, check=False,
                                capture_output=True, text=True, encoding='utf-8')
        print(result.stdout, end='')
        print(result.stderr, end='', file=sys.stderr)
        # kiem_an_danh.py vẫn trả mã 0 khi không đạt k/l, phải đọc kết quả.
        failed |= result.returncode != 0 or 'CHƯA ĐẠT' in result.stdout
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
