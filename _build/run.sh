#!/bin/sh
# one command: build, then icons, social images and descriptions
set -e
cd /home/claude/sitegen
python3 -I build.py
python3 -I icons.py
mkdir -p /home/claude/site_out/og
python3 -I /home/claude/og/make.py
python3 -I post_seo.py
