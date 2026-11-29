#!/bin/bash
echo "======== FARUQ SOC v1 ========"
echo "--- SQLi Check ---"
grep -i "OR '1'='1" server.log && echo "!!! ALERT: SQLi from 192.168.1.50 !!!" || echo "No SQLi"
echo ""
echo "--- Brute Force Check ---"
COUNT=$(grep -c "/admin" server.log)
echo "/admin hits: $COUNT"
if [ $COUNT -ge 3 ]; then echo "!!! ALERT: Brute Force on /admin - BLOCK 192.168.1.50 !!!"; fi
echo "======== SCAN COMPLETE ========"
