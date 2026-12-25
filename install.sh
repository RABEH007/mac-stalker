#!/data/data/com.termux/files/usr/bin/bash
# Install Mac Stalker dependencies inside Termux.
set -e

echo "تحديث الحزم وتثبيت Python و iproute2…"
pkg update -y || true
pkg install -y python iproute2

echo
echo "تم التثبيت. لتشغيل الأداة:"
echo "  python mac_stalker.py"
echo
echo "اختياري: إن أردت قراءة معلومات Wi-Fi من Termux:API:"
echo "  pkg install termux-api"
echo "  (ثبّت تطبيق Termux:API من F-Droid أو Google Play أيضًا)"
