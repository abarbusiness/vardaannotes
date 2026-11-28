"""
build_notes.py - Assembles the master ChapterNotes.html for Carbon and its Compounds
"""
import os
import sys
import make_svgs

target_path = r'c:\Users\Ankit Raj Sharma\Desktop\VARDAAN NOTES\vardaannotes\CBSE\Class10\Science\04CarbonAndItsCompounds\ChapterNotes.html'

def get_head_and_css():
    return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Carbon and Its Compounds - Class 10 Science - Vardaan Learning Institute</title>
    <link rel="icon" type="image/png" href="../../../../favicon.png">
    <link rel="apple-touch-icon" href="../../../../favicon.png">
    
    <!-- MATHJAX INTEGRATION -->
    <script>
        MathJax = {
            tex: {
                inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
                displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']],
                processEscapes: true
            },
            options: {
                ignoreHtmlClass: 'chem-svg|svg-card-container'
            }
        };
    </script>
    <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>

    <style>
        /* --- CSS VARIABLES (Vardaan Theming) --- */
        :root {
            --yellow-bg: #fff9c4;
            --yellow-border: #fbc02d;
            --green-bg: #e8f5e9;
            --green-border: #43a047;
            --blue-bg: #e3f2fd;
            --blue-border: #1e88e5;
            --pink-bg: #fce4ec;
            --pink-border: #d81b60;
            --text-main: #000000;
            --paper-bg: #ffffff;
            --accent-purple: #7e57c2;
            --meta-text: #666666;
            --example-bg: rgba(255, 255, 255, 0.6);
            --example-text: #444444;
            --toggle-bg: #eee;
            --toggle-border: #ccc;
            --icon-fill: #000;
            --red-border: #d32f2f;
            --card-bg: #f8fafc;
            --svg-border: #cbd5e1;
        }

        /* --- DARK MODE VARIABLES --- */
        html.dark-mode {
            --yellow-bg: #3f3a00;
            --yellow-border: #fdd835;
            --green-bg: #0f2e13;
            --green-border: #81c784;
            --blue-bg: #0d1b2a;
            --blue-border: #64b5f6;
            --pink-bg: #300815;
            --pink-border: #f06292;
            --text-main: #e0e0e0;
            --paper-bg: #000000;
            --accent-purple: #d1c4e9;
            --meta-text: #aaaaaa;
            --example-bg: rgba(255, 255, 255, 0.1);
            --example-text: #cccccc;
            --toggle-bg: #333;
            --toggle-border: #555;
            --icon-fill: #fff;
            --red-border: #ff8a80;
            --card-bg: #080a0f;
            --svg-border: #334155;
        }

        * { box-sizing: border-box; }

        mjx-container {
            max-width: 100% !important;
            overflow-x: visible !important;
            overflow-y: visible !important;
            display: inline-block !important;
            vertical-align: middle;
        }
        mjx-container::-webkit-scrollbar { display: none; }
        mjx-container { -ms-overflow-style: none; scrollbar-width: none; }

        body {
            background-color: var(--paper-bg);
            margin: 0; padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            color: var(--text-main);
            overflow-x: hidden;
            transition: background-color 0.3s ease, color 0.3s ease;
        }

        /* --- WATERMARK OVERLAY --- */
        .watermark-overlay {
            position: fixed;
            top: 0; left: 0;
            width: 100vw; height: 100vh;
            display: flex; flex-wrap: wrap;
            justify-content: center; align-items: center;
            pointer-events: none;
            z-index: 9999;
            transition: all 0.3s ease;
            mix-blend-mode: multiply;
        }
        .watermark-image {
            opacity: 0.1;
            max-width: 80%;
            transition: all 0.3s ease;
        }
        html.dark-mode .watermark-overlay { mix-blend-mode: screen; }
        html.dark-mode .watermark-image { filter: invert(1); opacity: 0.15; }

        /* --- PAPER SHEET CONTAINER --- */
        .paper-sheet {
            background-color: var(--paper-bg);
            width: 210mm;
            max-width: 100%;
            margin: 0 auto;
            padding: 20mm;
            box-sizing: border-box;
            border: none;
            transition: background-color 0.3s ease;
        }

        /* --- BRANDING HEADER --- */
        .branding-header {
            text-align: center;
            margin-bottom: 5px;
            border-bottom: 3px double var(--blue-border);
            padding-bottom: 15px;
        }
        .institute-name {
            font-size: 2.2rem;
            font-weight: 800;
            color: var(--blue-border);
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 5px;
        }
        .system-name {
            font-size: 1.1rem;
            color: var(--meta-text);
            letter-spacing: 3px;
            text-transform: uppercase;
        }
        .contact-info {
            font-size: 0.9rem;
            color: #666666;
            margin-top: 10px;
            font-weight: 600;
            letter-spacing: 0.5px;
            display: none;
            justify-content: center;
            gap: 20px;
            align-items: center;
        }
        .contact-info a { color: inherit; text-decoration: none; }

        /* --- BRANDING FOOTER --- */
        .branding-footer {
            text-align: center;
            margin-top: 60px;
            padding-top: 20px;
            border-top: 1px solid var(--toggle-border);
            color: var(--meta-text);
        }
        .created-by { font-size: 1rem; margin-bottom: 5px; font-weight: bold; }
        .powered-by { font-size: 0.9rem; color: var(--pink-border); font-style: italic; }

        /* --- TYPOGRAPHY --- */
        h1 {
            font-size: 2.2rem;
            color: var(--blue-border);
            text-align: center;
            margin-top: 5px;
            margin-bottom: 15px;
            text-transform: uppercase;
            border-bottom: 2px solid var(--blue-border);
            padding-bottom: 10px;
        }
        h2 {
            font-size: 1.55rem;
            color: var(--pink-border);
            margin-top: 40px;
            border-left: 5px solid var(--pink-border);
            padding-left: 15px;
            font-weight: 700;
        }
        h3 {
            font-size: 1.25rem;
            color: var(--accent-purple);
            margin-top: 25px;
            margin-bottom: 10px;
            text-decoration: underline;
            text-decoration-color: var(--accent-purple);
            text-decoration-thickness: 2px;
            text-underline-offset: 4px;
        }
        p, li { font-size: 1.05rem; line-height: 1.65; margin-bottom: 12px; }
        ul, ol { padding-left: 24px; }
        strong { color: var(--pink-border); }

        /* --- TABLES --- */
        .vardaan-table-container {
            width: 100%;
            overflow-x: auto;
            margin: 1.5rem 0;
        }
        .vardaan-table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            border: 1px solid var(--toggle-border);
        }
        .vardaan-table th {
            background-color: var(--blue-border);
            color: white;
            padding: 13px 15px;
            text-align: left;
            font-weight: 600;
            text-transform: uppercase;
            font-size: 0.88rem;
            letter-spacing: 0.8px;
        }
        .vardaan-table td {
            padding: 12px 15px;
            border-bottom: 1px solid var(--toggle-border);
            background-color: var(--paper-bg);
            font-size: 0.95rem;
        }
        .vardaan-table tr:last-child td { border-bottom: none; }
        .vardaan-table tr:nth-child(even) td { background-color: rgba(0, 0, 0, 0.015); }
        html.dark-mode .vardaan-table tr:nth-child(even) td { background-color: rgba(255, 255, 255, 0.025); }

        /* --- BOXES --- */
        .blue-box, .green-box, .yellow-box, .pink-box {
            border-radius: 8px; padding: 20px; margin: 25px 0; position: relative;
        }
        .blue-box { background-color: var(--blue-bg); border: 2px solid var(--blue-border); }
        .green-box { background-color: var(--green-bg); border: 2px solid var(--green-border); }
        .yellow-box { background-color: var(--yellow-bg); border: 2px solid var(--yellow-border); }
        .pink-box { background-color: var(--pink-bg); border: 2px solid var(--pink-border); }

        .box-label {
            position: absolute; top: -12px; right: 20px;
            background: var(--paper-bg); padding: 2px 10px;
            font-weight: bold; font-size: 0.8rem;
            text-transform: uppercase; border: 2px solid; border-radius: 4px;
        }
        .blue-box .box-label { color: var(--blue-border); border-color: var(--blue-border); }
        .green-box .box-label { color: var(--green-border); border-color: var(--green-border); }
        .yellow-box .box-label { color: #f9a825; border-color: var(--yellow-border); }
        .pink-box .box-label { color: var(--pink-border); border-color: var(--pink-border); }

        .question-box {
            background-color: transparent; border: 2px dashed var(--accent-purple);
            border-radius: 8px; padding: 20px; margin: 25px 0; position: relative;
        }
        html.dark-mode .question-box { border-color: #b39ddb; }
        .question-box .box-label {
            background-color: var(--paper-bg); color: var(--accent-purple);
            border: 2px solid var(--accent-purple); right: 20px; left: auto;
            position: absolute; top: -12px; padding: 2px 10px;
            font-weight: bold; font-size: 0.8rem; text-transform: uppercase; border-radius: 4px;
        }
        html.dark-mode .question-box .box-label { color: #b39ddb; border-color: #b39ddb; }
        .question-box strong:first-of-type {
            display: block;
            border-bottom: 1px dotted #ccc;
            padding-bottom: 8px;
            margin-bottom: 10px;
        }
        html.dark-mode .question-box strong:first-of-type { border-bottom-color: #555; }

        /* --- EXAM INSIGHTS --- */
        .exam-insight {
            background-color: var(--blue-bg);
            border: 2px solid var(--blue-border);
            border-radius: 8px;
            padding: 22px;
            margin: 30px 0;
            position: relative;
        }
        .insight-tag {
            position: absolute; top: -14px; left: 20px;
            background-color: var(--blue-border); color: #ffffff;
            padding: 2px 14px; font-weight: bold; font-size: 0.8rem;
            text-transform: uppercase; border-radius: 4px;
            border: 2px solid var(--blue-border); box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .insight-tag::before { content: '🎓'; margin-right: 8px; }
        .insight-container { display: flex; flex-direction: column; gap: 16px; margin-top: 8px; }
        .insight-card { padding: 6px 0; border-left: 3.5px solid var(--blue-border); padding-left: 15px; }
        .insight-card.pink { border-left-color: var(--pink-border); }
        .insight-card.yellow { border-left-color: var(--yellow-border); }
        .insight-card-title { margin: 0 0 5px 0; color: var(--blue-border); font-weight: 800; font-size: 1.02rem; }
        .insight-card.pink .insight-card-title { color: var(--pink-border); }
        .insight-card.yellow .insight-card-title { color: #b45309; }
        html.dark-mode .insight-card.yellow .insight-card-title { color: #fde047; }
        .insight-card-content { margin: 0; font-size: 1.02rem; line-height: 1.6; }

        /* --- ACTIVITIES --- */
        .activity-box {
            border: 2px dashed var(--pink-border); border-radius: 10px;
            padding: 1.2rem 1.5rem; margin: 2rem 0;
            background-color: rgba(216, 27, 96, 0.03); position: relative;
        }
        .activity-label {
            position: absolute; top: -14px; left: 18px;
            background: var(--paper-bg); padding: 3px 14px;
            font-weight: 700; font-size: 0.72rem; text-transform: uppercase;
            color: var(--pink-border); border: 1.5px solid var(--pink-border);
            border-radius: 20px;
        }
        .activity-box h3 { margin-top: 8px; font-size: 1.05rem; color: var(--pink-border); text-transform: uppercase; text-decoration: none; }

        /* --- FORMULA BADGE --- */
        .formula-badge {
            display: inline-block;
            background: #fff176;
            border-left: 5px solid #fbc02d;
            color: #212121;
            padding: 8px 18px;
            border-radius: 3px;
            font-weight: 700;
            margin: 12px 0;
            font-size: 0.98rem;
            box-shadow: 2px 2px 8px rgba(0,0,0,0.05);
            line-height: 1.45;
        }
        html.dark-mode .formula-badge {
            background: #4a3e00;
            border-left-color: #fdd835;
            color: #fef08a;
        }

        /* --- SVG CARD CONTAINER (PREMIUM CRISP PRESENTATION) --- */
        .svg-card-container {
            margin: 28px 0;
            text-align: center;
            background: var(--card-bg);
            border: 1px solid var(--toggle-border);
            border-radius: 12px;
            padding: 16px;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
            overflow: hidden;
        }
        .svg-title {
            font-size: 0.95rem;
            font-weight: 700;
            color: var(--blue-border);
            margin-bottom: 12px;
            letter-spacing: 0.6px;
            text-transform: uppercase;
        }
        .chem-svg {
            display: block;
            margin: 0 auto;
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            transition: all 0.3s ease;
        }

        /* --- IMAGE PLACEHOLDER (USER ADDS IMAGES MANUALLY) --- */
        .image-placeholder {
            border: 2px dashed var(--toggle-border);
            background: rgba(0, 0, 0, 0.02);
            border-radius: 8px;
            padding: 24px 16px;
            margin: 24px auto;
            max-width: 85%;
            text-align: center;
        }
        html.dark-mode .image-placeholder {
            background: rgba(255, 255, 255, 0.02);
            border-color: #444;
        }
        .placeholder-icon {
            font-size: 1.8rem;
            margin-bottom: 6px;
        }
        .placeholder-title {
            font-weight: 700;
            font-size: 0.95rem;
            color: var(--blue-border);
            margin-bottom: 4px;
        }
        .placeholder-desc {
            font-size: 0.85rem;
            color: var(--meta-text);
            font-style: italic;
        }

        /* --- THEME TOGGLE --- */
        .theme-toggle {
            position: fixed; top: 20px; right: 20px;
            width: 44px; height: 44px; border-radius: 50%;
            background: var(--toggle-bg); border: 1px solid var(--toggle-border);
            cursor: pointer; z-index: 10000;
            display: flex; align-items: center; justify-content: center;
            overflow: hidden; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
            transition: all 0.3s ease;
        }
        .icon-sun, .icon-moon { position: absolute; transition: all 0.5s ease; stroke: var(--icon-fill); }
        .icon-sun { opacity: 0; transform: scale(0.5) rotate(-90deg); }
        html.dark-mode .icon-moon { opacity: 0; transform: scale(0.5) rotate(90deg); }
        html.dark-mode .icon-sun { opacity: 1; transform: scale(1) rotate(0deg); }

        /* --- STRICT PRINT CONFIGURATION --- */
        @media print {
            body {
                background-color: #ffffff !important;
                color: #000000 !important;
                -webkit-print-color-adjust: exact;
                print-color-adjust: exact;
            }
            .branding-header {
                background-color: white !important;
                border-bottom: 2px solid var(--blue-border) !important;
                padding: 10px 0 !important; margin: 0 !important;
                margin-bottom: 20px !important;
                display: flex; flex-direction: column;
                justify-content: center; align-items: center;
            }
            .paper-sheet {
                width: 100% !important; margin: 0 !important;
                padding: 0 !important;
                box-shadow: none !important;
            }
            .theme-toggle, .branding-footer { display: none !important; }
            .contact-info { display: flex !important; }
            .watermark-overlay {
                display: flex !important; position: fixed !important;
                z-index: 999 !important; opacity: 0.8 !important;
                mix-blend-mode: multiply !important; left: 0 !important;
                top: 0 !important; width: 100% !important; height: 100% !important;
                pointer-events: none !important;
                -webkit-print-color-adjust: exact; print-color-adjust: exact;
            }
            .watermark-image {
                filter: none !important; max-width: 70% !important;
                opacity: 0.2 !important; -webkit-print-color-adjust: exact;
                print-color-adjust: exact;
            }
            @page {
                size: A4; margin: 2cm;
                @bottom-left { content: none; }
                @bottom-right { content: none; }
                @bottom-center {
                    content: counter(page); display: block;
                    width: 30px; height: 30px; background-color: #d81b60; 
                    color: #ffffff; border-radius: 50%;
                    font-family: 'Segoe UI', sans-serif; font-size: 11pt;
                    font-weight: bold; text-align: center; line-height: 30px;
                    margin: 0 auto;
                }
            }
        }
    </style>
</head>
<body>

    <!-- WATERMARK OVERLAY -->
    <div class="watermark-overlay">
        <img src="https://res.cloudinary.com/dxwszplz7/image/upload/v1765105606/VARDAAN_watermark_jxdqqb.jpg" alt="Vardaan Watermark" class="watermark-image">
    </div>

    <!-- THEME TOGGLE BUTTON -->
    <button class="theme-toggle" onclick="toggleTheme()" aria-label="Toggle Theme">
        <svg class="icon-moon" xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
        <svg class="icon-sun" xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
    </button>

    <div class="paper-sheet">
        <div class="branding-header">
            <div class="institute-name">Vardaan Learning Institute</div>
            <div class="system-name">Class 10 Science &bull; Master Chapter Notes</div>
            <div class="contact-info">
                <span>&#127758; vardaanlearning.com</span>
                <span>&#128222; 9508841336</span>
                <span>Team Vardaan &hearts;</span>
            </div>
        </div>

        <h1>CARBON AND ITS COMPOUNDS</h1>
        <p style="text-align: center; color: var(--meta-text); margin-bottom: 25px;">Chapter 04 &bull; High-Fidelity Board Study Module &bull; 100/100 Target Blueprint</p>
'''
