"""
assemble_all.py - Assembles all parts into ChapterNotes.html
"""
import os
import sys

# Ensure current directory is on path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

import build_notes
import build_sections_part1
import build_sections_part2
import build_sections_part3
import build_sections_part4

def assemble():
    output_path = os.path.join(current_dir, 'ChapterNotes.html')
    print("Starting assembly...")
    
    part1 = build_notes.get_head_and_css()
    part2 = build_sections_part1.get_sections_1_to_5()
    part3 = build_sections_part2.get_sections_6_to_10()
    part4 = build_sections_part3.get_sections_11_and_12()
    part5 = build_sections_part4.get_sections_13_to_end()
    
    full_html = part1 + part2 + part3 + part4 + part5
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
        
    print(f"Assembly complete! Written {len(full_html)} characters ({len(full_html.splitlines())} lines) to {output_path}")

if __name__ == '__main__':
    assemble()

