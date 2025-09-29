#!/usr/bin/env python3
import re
import json
import sys
from typing import Tuple

def read_params(path):
    n = e = ct = None
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.lower().startswith("n"):
                n = int(line.split("=")[1].strip(), 0)
            elif line.lower().startswith("e"):
                e = int(line.split("=")[1].strip(), 0)
            elif line.lower().startswith("ct") or line.lower().startswith("c"):
                ct = int(line.split("=")[1].strip(), 0)
    if n is None or e is None or ct is None:
        raise ValueError("File chưa đủ n, e, ct")
    return n, e, ct