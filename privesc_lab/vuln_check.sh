echo "=== SYSTEM INFO ==="
id
whoami
uname -a
echo "=== SUDO CHECK ==="
sudo -l 2>&1 | head -20
echo "=== SUID BINARIES ==="
find /data/data/com.termux/files/usr/bin -perm -4000 2>/dev/null | head -10
echo "=== WRITABLE FILES ==="
ls -la /data/data/com.termux/files/home/privesc_lab/
