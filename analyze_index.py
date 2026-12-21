#!/usr/bin/env python3
"""Analyze index.html structure and identify issues."""

import re
from pathlib import Path

INDEX_PATH = "demotuxnest/index.html"

def analyze_html():
    with open(INDEX_PATH, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.split('\n')
    print(f"Total lines: {len(lines)}")
    
    # Find section markers
    sections = []
    for i, line in enumerate(lines):
        if 'class="features"' in line or 'id="features"' in line:
            sections.append(('features', i + 1))
        elif 'class="how-it-works"' in line or 'id="how-it-works"' in line:
            sections.append(('how-it-works', i + 1))
        elif 'class="platforms"' in line or 'id="platforms"' in line:
            sections.append(('platforms', i + 1))
        elif 'class="open-source"' in line or 'id="open-source"' in line:
            sections.append(('open-source', i + 1))
        elif 'class="cta"' in line or 'id="cta"' in line:
            sections.append(('cta', i + 1))
    
    print("\n=== Section locations ===")
    for name, line in sections:
        print(f"{name}: line {line}")
    
    # Check navigation links
    print("\n=== Navigation links ===")
    nav_links = []
    for i, line in enumerate(lines):
        if 'href="#' in line and ('features' in line or 'platforms' in line or 'code' in line or 'docs' in line or 'community' in line):
            nav_links.append((i + 1, line.strip()))
    
    for line_num, link in nav_links:
        print(f"Line {line_num}: {link}")
    
    # Check hero section
    print("\n=== Hero section ===")
    hero_found = False
    for i, line in enumerate(lines[:80]):
        if 'hero' in line.lower() or 'download' in line.lower():
            hero_found = True
            print(f"Line {i + 1}: {line.strip()}")
    
    # Check for broken resource paths
    print("\n=== Potential path issues ===")
    for i, line in enumerate(lines):
        if '.github/' in line or 'pages' in line.lower():
            print(f"Line {i + 1}: {line.strip()}")

if __name__ == "__main__":
    analyze_html()
