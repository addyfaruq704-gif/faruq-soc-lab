#!/bin/bash
# If this script was sudo NOPASSWD, attacker wins
cat /etc/shadow 2>&1 | head -2
echo "If you can read shadow, you are root"
