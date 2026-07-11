#!/usr/bin/env bash
# exit on error
set -o errexit

# Cài đặt các thư viện cần thiết
pip install -r requirements.txt

# Gom các tệp tĩnh (static files)
python manage.py collectstatic --no-input

# Chạy migrations cơ sở dữ liệu
python manage.py migrate
