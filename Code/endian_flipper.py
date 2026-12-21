#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 10 19:50:16 2026
"""

from pathlib import Path

data = Path("flash.hex").read_bytes()
out = bytearray()

for i in range(0, len(data), 4):
    group = data[i:i + 4]
    out.extend(group[::-1] if len(group) == 4 else group)

Path("output.bin").write_bytes(out)
