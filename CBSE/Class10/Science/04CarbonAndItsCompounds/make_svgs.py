"""
make_svgs.py - High-fidelity chemical structure and electron dot SVGs
Strictly compliant with SVG standards:
- NO HTML tags (<sub>, <sup>, <br>) inside <svg>
- Pure UTF-8 Unicode characters for subscripts (₀-₉), symbols (•, →, −, ≡, °)
- Proper NCERT-standard electron dot structures (including Hydrogen duplet circles!)
- Fully responsive, beautiful in Light and Dark modes.
"""

def card_wrap(svg_content, title=""):
    title_html = f'<div class="svg-title">{title}</div>' if title else ''
    return f'<div class="svg-card-container">{title_html}{svg_content}</div>'

def get_svg_h2():
    svg = '''<svg viewBox="0 0 340 180" width="100%" height="180" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="340" height="180" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- H1 & H2 Duplet Shells -->
  <circle cx="130" cy="85" r="54" fill="rgba(56, 189, 248, 0.1)" stroke="#0284c7" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="210" cy="85" r="54" fill="rgba(56, 189, 248, 0.1)" stroke="#0284c7" stroke-width="2" stroke-dasharray="5 3"/>
  <!-- Nuclei -->
  <circle cx="104" cy="85" r="16" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="104" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <circle cx="236" cy="85" r="16" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="236" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <!-- Shared Electron Pair in overlap zone -->
  <circle cx="170" cy="72" r="5.5" fill="#FC7917" stroke="#ffffff" stroke-width="1.5"/>
  <circle cx="170" cy="98" r="5.5" fill="#0284c7" stroke="#ffffff" stroke-width="1.5"/>
  <!-- Captions -->
  <text x="170" y="155" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="600" fill="var(--text-main)" text-anchor="middle">1 Shared Pair → Single Covalent Bond (H − H)</text>
</svg>'''
    return card_wrap(svg, "Formation of Hydrogen Molecule (H₂)")

def get_svg_cl2():
    svg = '''<svg viewBox="0 0 380 180" width="100%" height="180" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="380" height="180" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Shells -->
  <circle cx="140" cy="85" r="62" fill="rgba(16, 185, 129, 0.08)" stroke="#10b981" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="240" cy="85" r="62" fill="rgba(16, 185, 129, 0.08)" stroke="#10b981" stroke-width="2" stroke-dasharray="5 3"/>
  <!-- Nuclei -->
  <circle cx="112" cy="85" r="18" fill="#d1fae5" stroke="#059669" stroke-width="2"/>
  <text x="112" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">Cl</text>
  <circle cx="268" cy="85" r="18" fill="#d1fae5" stroke="#059669" stroke-width="2"/>
  <text x="268" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#047857" text-anchor="middle">Cl</text>
  <!-- Cl1 Non-bonding electrons -->
  <circle cx="95" cy="55" r="4" fill="#10b981"/><circle cx="115" cy="45" r="4" fill="#10b981"/>
  <circle cx="95" cy="115" r="4" fill="#10b981"/><circle cx="115" cy="125" r="4" fill="#10b981"/>
  <circle cx="80" cy="80" r="4" fill="#10b981"/><circle cx="80" cy="95" r="4" fill="#10b981"/>
  <!-- Cl2 Non-bonding electrons -->
  <circle cx="285" cy="55" r="4" fill="#10b981"/><circle cx="265" cy="45" r="4" fill="#10b981"/>
  <circle cx="285" cy="115" r="4" fill="#10b981"/><circle cx="265" cy="125" r="4" fill="#10b981"/>
  <circle cx="300" cy="80" r="4" fill="#10b981"/><circle cx="300" cy="95" r="4" fill="#10b981"/>
  <!-- Shared Electron Pair in overlap -->
  <circle cx="190" cy="72" r="5" fill="#FC7917" stroke="#ffffff" stroke-width="1.5"/>
  <circle cx="190" cy="98" r="5" fill="#059669" stroke="#ffffff" stroke-width="1.5"/>
  <!-- Caption -->
  <text x="190" y="162" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="600" fill="var(--text-main)" text-anchor="middle">Both Cl atoms achieve stable Octet → Cl − Cl Single Bond</text>
</svg>'''
    return card_wrap(svg, "Formation of Chlorine Molecule (Cl₂)")

def get_svg_o2():
    svg = '''<svg viewBox="0 0 360 180" width="100%" height="180" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="360" height="180" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- O1 & O2 Shells -->
  <circle cx="135" cy="85" r="60" fill="rgba(239, 68, 68, 0.08)" stroke="#ef4444" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="225" cy="85" r="60" fill="rgba(239, 68, 68, 0.08)" stroke="#ef4444" stroke-width="2" stroke-dasharray="5 3"/>
  <!-- Nuclei -->
  <circle cx="105" cy="85" r="18" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
  <text x="105" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#b91c1c" text-anchor="middle">O</text>
  <circle cx="255" cy="85" r="18" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
  <text x="255" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#b91c1c" text-anchor="middle">O</text>
  <!-- O1 unshared pairs -->
  <circle cx="90" cy="50" r="4" fill="#ef4444"/><circle cx="108" cy="42" r="4" fill="#ef4444"/>
  <circle cx="90" cy="120" r="4" fill="#ef4444"/><circle cx="108" cy="128" r="4" fill="#ef4444"/>
  <!-- O2 unshared pairs -->
  <circle cx="270" cy="50" r="4" fill="#ef4444"/><circle cx="252" cy="42" r="4" fill="#ef4444"/>
  <circle cx="270" cy="120" r="4" fill="#ef4444"/><circle cx="252" cy="128" r="4" fill="#ef4444"/>
  <!-- 2 Shared Electron Pairs (4 electrons) -->
  <circle cx="174" cy="74" r="5" fill="#FC7917" stroke="#fff" stroke-width="1.2"/>
  <circle cx="186" cy="74" r="5" fill="#ef4444" stroke="#fff" stroke-width="1.2"/>
  <circle cx="174" cy="96" r="5" fill="#FC7917" stroke="#fff" stroke-width="1.2"/>
  <circle cx="186" cy="96" r="5" fill="#ef4444" stroke="#fff" stroke-width="1.2"/>
  <!-- Caption -->
  <text x="180" y="162" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="600" fill="var(--text-main)" text-anchor="middle">2 Shared Pairs (4 electrons) → Double Covalent Bond (O = O)</text>
</svg>'''
    return card_wrap(svg, "Formation of Oxygen Molecule (O₂) - Double Bond")

def get_svg_n2():
    svg = '''<svg viewBox="0 0 360 180" width="100%" height="180" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="360" height="180" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- N1 & N2 Shells -->
  <circle cx="135" cy="85" r="62" fill="rgba(147, 51, 234, 0.08)" stroke="#9333ea" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="225" cy="85" r="62" fill="rgba(147, 51, 234, 0.08)" stroke="#9333ea" stroke-width="2" stroke-dasharray="5 3"/>
  <!-- Nuclei -->
  <circle cx="102" cy="85" r="18" fill="#f3e8ff" stroke="#7e22ce" stroke-width="2"/>
  <text x="102" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#6b21a8" text-anchor="middle">N</text>
  <circle cx="258" cy="85" r="18" fill="#f3e8ff" stroke="#7e22ce" stroke-width="2"/>
  <text x="258" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#6b21a8" text-anchor="middle">N</text>
  <!-- Lone pairs -->
  <circle cx="82" cy="80" r="4" fill="#9333ea"/><circle cx="82" cy="94" r="4" fill="#9333ea"/>
  <circle cx="278" cy="80" r="4" fill="#9333ea"/><circle cx="278" cy="94" r="4" fill="#9333ea"/>
  <!-- 3 Shared Pairs (6 electrons) -->
  <circle cx="174" cy="67" r="4.8" fill="#FC7917" stroke="#fff" stroke-width="1.2"/>
  <circle cx="186" cy="67" r="4.8" fill="#9333ea" stroke="#fff" stroke-width="1.2"/>
  <circle cx="174" cy="85" r="4.8" fill="#FC7917" stroke="#fff" stroke-width="1.2"/>
  <circle cx="186" cy="85" r="4.8" fill="#9333ea" stroke="#fff" stroke-width="1.2"/>
  <circle cx="174" cy="103" r="4.8" fill="#FC7917" stroke="#fff" stroke-width="1.2"/>
  <circle cx="186" cy="103" r="4.8" fill="#9333ea" stroke="#fff" stroke-width="1.2"/>
  <!-- Caption -->
  <text x="180" y="162" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="600" fill="var(--text-main)" text-anchor="middle">3 Shared Pairs (6 electrons) → Triple Covalent Bond (N ≡ N)</text>
</svg>'''
    return card_wrap(svg, "Formation of Nitrogen Molecule (N₂) - Triple Bond")

def get_svg_h2o():
    svg = '''<svg viewBox="0 0 340 210" width="100%" height="210" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="340" height="210" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Oxygen Central Shell -->
  <circle cx="170" cy="95" r="58" fill="rgba(239, 68, 68, 0.08)" stroke="#ef4444" stroke-width="2" stroke-dasharray="5 3"/>
  <!-- 2 Hydrogen Duplet Shells overlapping with O -->
  <circle cx="112" cy="138" r="32" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4 2"/>
  <circle cx="228" cy="138" r="32" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4 2"/>
  <!-- Oxygen Nucleus -->
  <circle cx="170" cy="80" r="18" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
  <text x="170" y="85" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#b91c1c" text-anchor="middle">O</text>
  <!-- H Nuclei -->
  <circle cx="98" cy="150" r="13" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
  <text x="98" y="155" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <circle cx="242" cy="150" r="13" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
  <text x="242" y="155" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <!-- O Lone Pairs (top) -->
  <circle cx="158" cy="50" r="4" fill="#ef4444"/><circle cx="170" cy="46" r="4" fill="#ef4444"/>
  <circle cx="184" cy="50" r="4" fill="#ef4444"/><circle cx="194" cy="58" r="4" fill="#ef4444"/>
  <!-- Shared Pairs inside overlap -->
  <circle cx="132" cy="116" r="4.5" fill="#ef4444" stroke="#fff" stroke-width="1"/>
  <circle cx="140" cy="125" r="4.5" fill="#0284c7" stroke="#fff" stroke-width="1"/>
  <circle cx="208" cy="116" r="4.5" fill="#ef4444" stroke="#fff" stroke-width="1"/>
  <circle cx="200" cy="125" r="4.5" fill="#0284c7" stroke="#fff" stroke-width="1"/>
  <!-- Caption -->
  <text x="170" y="195" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">Water (H₂O): 2 Single Covalent Bonds + 2 Lone Pairs on O</text>
</svg>'''
    return card_wrap(svg, "Electron Dot Structure of Water (H₂O)")

def get_svg_nh3():
    svg = '''<svg viewBox="0 0 340 220" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="340" height="220" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Central Nitrogen Octet Shell -->
  <circle cx="170" cy="98" r="56" fill="rgba(147, 51, 234, 0.08)" stroke="#9333ea" stroke-width="2" stroke-dasharray="5 3"/>
  <!-- 3 Hydrogen Duplet Shells -->
  <circle cx="108" cy="135" r="30" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4 2"/>
  <circle cx="170" cy="165" r="30" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4 2"/>
  <circle cx="232" cy="135" r="30" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4 2"/>
  <!-- Nitrogen Nucleus -->
  <circle cx="170" cy="85" r="17" fill="#f3e8ff" stroke="#7e22ce" stroke-width="2"/>
  <text x="170" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#6b21a8" text-anchor="middle">N</text>
  <!-- H Nuclei -->
  <circle cx="95" cy="145" r="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
  <text x="95" y="149" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <circle cx="170" cy="180" r="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
  <text x="170" y="184" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <circle cx="245" cy="145" r="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
  <text x="245" y="149" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <!-- Lone Pair on N -->
  <circle cx="164" cy="52" r="4" fill="#9333ea"/><circle cx="176" cy="52" r="4" fill="#9333ea"/>
  <!-- 3 Shared Pairs in overlaps -->
  <circle cx="130" cy="118" r="4.2" fill="#9333ea" stroke="#fff" stroke-width="1"/>
  <circle cx="123" cy="126" r="4.2" fill="#0284c7" stroke="#fff" stroke-width="1"/>
  <circle cx="165" cy="140" r="4.2" fill="#9333ea" stroke="#fff" stroke-width="1"/>
  <circle cx="175" cy="140" r="4.2" fill="#0284c7" stroke="#fff" stroke-width="1"/>
  <circle cx="210" cy="118" r="4.2" fill="#9333ea" stroke="#fff" stroke-width="1"/>
  <circle cx="217" cy="126" r="4.2" fill="#0284c7" stroke="#fff" stroke-width="1"/>
  <!-- Caption -->
  <text x="170" y="210" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="var(--text-main)" text-anchor="middle">Ammonia (NH₃): 3 Single N−H Bonds + 1 Lone Pair on N</text>
</svg>'''
    return card_wrap(svg, "Electron Dot Structure of Ammonia (NH₃)")

def get_svg_ch4():
    svg = '''<svg viewBox="0 0 340 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="340" height="240" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Carbon Central Octet Shell -->
  <circle cx="170" cy="120" r="58" fill="rgba(252, 121, 23, 0.08)" stroke="#FC7917" stroke-width="2" stroke-dasharray="5 3"/>
  <!-- 4 Hydrogen Duplet Shells -->
  <circle cx="170" cy="58" r="30" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4 2"/>
  <circle cx="170" cy="182" r="30" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4 2"/>
  <circle cx="108" cy="120" r="30" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4 2"/>
  <circle cx="232" cy="120" r="30" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="4 2"/>
  <!-- Carbon Nucleus -->
  <circle cx="170" cy="120" r="17" fill="#ffedd5" stroke="#ea580c" stroke-width="2"/>
  <text x="170" y="125" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#c2410c" text-anchor="middle">C</text>
  <!-- 4 Hydrogen Nuclei -->
  <circle cx="170" cy="45" r="11" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
  <text x="170" y="49" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <circle cx="170" cy="195" r="11" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
  <text x="170" y="199" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <circle cx="95" cy="120" r="11" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
  <text x="95" y="124" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <circle cx="245" cy="120" r="11" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
  <text x="245" y="124" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
  <!-- 4 Shared Electron Pairs in overlaps -->
  <!-- Top Pair -->
  <circle cx="166" cy="80" r="4" fill="#FC7917" stroke="#fff" stroke-width="1"/>
  <circle cx="174" cy="80" r="4" fill="#0284c7" stroke="#fff" stroke-width="1"/>
  <!-- Bottom Pair -->
  <circle cx="166" cy="160" r="4" fill="#FC7917" stroke="#fff" stroke-width="1"/>
  <circle cx="174" cy="160" r="4" fill="#0284c7" stroke="#fff" stroke-width="1"/>
  <!-- Left Pair -->
  <circle cx="130" cy="116" r="4" fill="#FC7917" stroke="#fff" stroke-width="1"/>
  <circle cx="130" cy="124" r="4" fill="#0284c7" stroke="#fff" stroke-width="1"/>
  <!-- Right Pair -->
  <circle cx="210" cy="116" r="4" fill="#FC7917" stroke="#fff" stroke-width="1"/>
  <circle cx="210" cy="124" r="4" fill="#0284c7" stroke="#fff" stroke-width="1"/>
  <!-- Caption -->
  <text x="170" y="230" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="var(--text-main)" text-anchor="middle">Tetravalent Carbon shares 4 electron pairs → 4 C−H Single Bonds</text>
</svg>'''
    return card_wrap(svg, "Electron Dot Structure of Methane (CH₄)")

def get_svg_co2():
    svg = '''<svg viewBox="0 0 420 180" width="100%" height="180" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="420" height="180" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Shells for O, C, O -->
  <circle cx="105" cy="85" r="58" fill="rgba(239, 68, 68, 0.08)" stroke="#ef4444" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="210" cy="85" r="62" fill="rgba(252, 121, 23, 0.08)" stroke="#FC7917" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="315" cy="85" r="58" fill="rgba(239, 68, 68, 0.08)" stroke="#ef4444" stroke-width="2" stroke-dasharray="5 3"/>
  <!-- Nuclei -->
  <circle cx="75" cy="85" r="17" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
  <text x="75" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#b91c1c" text-anchor="middle">O</text>
  <circle cx="210" cy="85" r="18" fill="#ffedd5" stroke="#ea580c" stroke-width="2"/>
  <text x="210" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#c2410c" text-anchor="middle">C</text>
  <circle cx="345" cy="85" r="17" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
  <text x="345" y="90" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="700" fill="#b91c1c" text-anchor="middle">O</text>
  <!-- O1 unshared pairs -->
  <circle cx="58" cy="62" r="4" fill="#ef4444"/><circle cx="72" cy="52" r="4" fill="#ef4444"/>
  <circle cx="58" cy="108" r="4" fill="#ef4444"/><circle cx="72" cy="118" r="4" fill="#ef4444"/>
  <!-- Left Double Bond (4 shared electrons) -->
  <circle cx="150" cy="74" r="4.5" fill="#ef4444" stroke="#fff" stroke-width="1"/>
  <circle cx="162" cy="74" r="4.5" fill="#FC7917" stroke="#fff" stroke-width="1"/>
  <circle cx="150" cy="96" r="4.5" fill="#ef4444" stroke="#fff" stroke-width="1"/>
  <circle cx="162" cy="96" r="4.5" fill="#FC7917" stroke="#fff" stroke-width="1"/>
  <!-- Right Double Bond (4 shared electrons) -->
  <circle cx="258" cy="74" r="4.5" fill="#FC7917" stroke="#fff" stroke-width="1"/>
  <circle cx="270" cy="74" r="4.5" fill="#ef4444" stroke="#fff" stroke-width="1"/>
  <circle cx="258" cy="96" r="4.5" fill="#FC7917" stroke="#fff" stroke-width="1"/>
  <circle cx="270" cy="96" r="4.5" fill="#ef4444" stroke="#fff" stroke-width="1"/>
  <!-- O2 unshared pairs -->
  <circle cx="362" cy="62" r="4" fill="#ef4444"/><circle cx="348" cy="52" r="4" fill="#ef4444"/>
  <circle cx="362" cy="108" r="4" fill="#ef4444"/><circle cx="348" cy="118" r="4" fill="#ef4444"/>
  <!-- Caption -->
  <text x="210" y="162" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="600" fill="var(--text-main)" text-anchor="middle">Linear Geometry: Carbon forms Two Double Bonds (O = C = O)</text>
</svg>'''
    return card_wrap(svg, "Electron Dot Structure of Carbon Dioxide (CO₂)")

def get_svg_s8():
    svg = '''<svg viewBox="0 0 380 230" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="380" height="230" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Crown Ring Bonds -->
  <polyline points="70,90 115,150 160,90 205,150 250,90 295,150 340,90 205,45 70,90" fill="none" stroke="#eab308" stroke-width="3" stroke-linejoin="round"/>
  <!-- 8 Sulfur Nodes -->
  <circle cx="70" cy="90" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
  <text x="70" y="95" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#854d0e" text-anchor="middle">S</text>
  <circle cx="160" cy="90" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
  <text x="160" y="95" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#854d0e" text-anchor="middle">S</text>
  <circle cx="250" cy="90" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
  <text x="250" y="95" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#854d0e" text-anchor="middle">S</text>
  <circle cx="340" cy="90" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
  <text x="340" y="95" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#854d0e" text-anchor="middle">S</text>
  <circle cx="115" cy="150" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
  <text x="115" y="155" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#854d0e" text-anchor="middle">S</text>
  <circle cx="205" cy="150" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
  <text x="205" y="155" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#854d0e" text-anchor="middle">S</text>
  <circle cx="295" cy="150" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
  <text x="295" y="155" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#854d0e" text-anchor="middle">S</text>
  <circle cx="205" cy="45" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>
  <text x="205" y="50" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#854d0e" text-anchor="middle">S</text>
  <!-- Explanatory note -->
  <text x="190" y="195" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#ca8a04" text-anchor="middle">Puckered "Crown" Ring Configuration</text>
  <text x="190" y="215" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="var(--text-main)" text-anchor="middle">Each Sulfur atom shares 2 electrons (1 with each neighbor) to complete its Octet</text>
</svg>'''
    return card_wrap(svg, "Puckered Crown Ring of Sulphur (S₈)")

def get_svg_allotropes():
    svg = '''<svg viewBox="0 0 680 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="680" height="240" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Sub-panel 1: Diamond -->
  <g transform="translate(10, 10)">
    <rect width="210" height="220" rx="8" fill="rgba(56, 189, 248, 0.05)" stroke="#38bdf8" stroke-width="1"/>
    <text x="105" y="25" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#0284c7" text-anchor="middle">DIAMOND</text>
    <!-- Bonds -->
    <line x1="105" y1="100" x2="105" y2="50" stroke="#0284c7" stroke-width="3"/>
    <line x1="105" y1="100" x2="55" y2="135" stroke="#0284c7" stroke-width="3"/>
    <line x1="105" y1="100" x2="155" y2="135" stroke="#0284c7" stroke-width="3"/>
    <line x1="105" y1="100" x2="115" y2="160" stroke="#0284c7" stroke-width="3" stroke-dasharray="3 2"/>
    <!-- Atoms -->
    <circle cx="105" cy="50" r="9" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/>
    <circle cx="55" cy="135" r="9" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/>
    <circle cx="155" cy="135" r="9" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/>
    <circle cx="115" cy="160" r="9" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/>
    <circle cx="105" cy="100" r="11" fill="#FC7917" stroke="#ea580c" stroke-width="2"/>
    <!-- Notes -->
    <text x="105" y="190" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">• Rigid 3D Tetrahedral</text>
    <text x="105" y="205" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">• Hardest, Non-conductor</text>
  </g>

  <!-- Sub-panel 2: Graphite -->
  <g transform="translate(235, 10)">
    <rect width="210" height="220" rx="8" fill="rgba(16, 185, 129, 0.05)" stroke="#10b981" stroke-width="1"/>
    <text x="105" y="25" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">GRAPHITE</text>
    <!-- Layer 1 Hexagons -->
    <polygon points="60,60 85,45 110,60 110,85 85,100 60,85" fill="none" stroke="#10b981" stroke-width="2.5"/>
    <polygon points="110,60 135,45 160,60 160,85 135,100 110,85" fill="none" stroke="#10b981" stroke-width="2.5"/>
    <!-- Weak Interlayer Forces -->
    <line x1="85" y1="100" x2="85" y2="135" stroke="#94a3b8" stroke-width="1.8" stroke-dasharray="3 3"/>
    <line x1="135" y1="100" x2="135" y2="135" stroke="#94a3b8" stroke-width="1.8" stroke-dasharray="3 3"/>
    <!-- Layer 2 Hexagons -->
    <polygon points="60,150 85,135 110,150 110,175 85,190 60,175" fill="none" stroke="#10b981" stroke-width="2.5"/>
    <polygon points="110,150 135,135 160,150 160,175 135,190 110,175" fill="none" stroke="#10b981" stroke-width="2.5"/>
    <!-- Notes -->
    <text x="105" y="205" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">• Hexagonal Planar Sheets</text>
    <text x="105" y="218" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">• Slippery • Good Conductor</text>
  </g>

  <!-- Sub-panel 3: C60 Fullerene -->
  <g transform="translate(460, 10)">
    <rect width="210" height="220" rx="8" fill="rgba(216, 27, 96, 0.05)" stroke="#d81b60" stroke-width="1"/>
    <text x="105" y="25" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#be185d" text-anchor="middle">BUCKMINSTERFULLERENE (C₆₀)</text>
    <!-- Soccer-ball Cage Shape -->
    <polygon points="105,75 125,90 117,112 93,112 85,90" fill="#fce4ec" stroke="#d81b60" stroke-width="2.2"/>
    <polyline points="105,75 105,55 128,45 142,65 125,90" fill="none" stroke="#d81b60" stroke-width="2"/>
    <polyline points="125,90 148,96 142,120 117,112" fill="none" stroke="#d81b60" stroke-width="2"/>
    <polyline points="117,112 110,135 88,135 93,112" fill="none" stroke="#d81b60" stroke-width="2"/>
    <polyline points="93,112 68,120 62,96 85,90" fill="none" stroke="#d81b60" stroke-width="2"/>
    <polyline points="85,90 68,65 82,45 105,55" fill="none" stroke="#d81b60" stroke-width="2"/>
    <circle cx="105" cy="90" r="60" fill="none" stroke="#f472b6" stroke-width="1" stroke-dasharray="4 2"/>
    <!-- Notes -->
    <text x="105" y="185" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">• Geodesic Dome / Football</text>
    <text x="105" y="200" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">• 20 Hexagons + 12 Pentagons</text>
    <text x="105" y="215" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">• Cages of 60 Carbon Atoms</text>
  </g>
</svg>'''
    return card_wrap(svg, "Structural Comparison of Allotropes of Carbon")

def get_svg_ethane():
    svg = '''<svg viewBox="0 0 560 200" width="100%" height="200" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="560" height="200" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Part A: Structural Formula -->
  <g transform="translate(15, 10)">
    <text x="110" y="22" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#0284c7" text-anchor="middle">Structural Formula</text>
    <!-- C-C central bond -->
    <line x1="85" y1="90" x2="135" y2="90" stroke="#0284c7" stroke-width="3"/>
    <!-- C1 Bonds -->
    <line x1="85" y1="90" x2="48" y2="90" stroke="#0284c7" stroke-width="2.5"/>
    <line x1="85" y1="90" x2="85" y2="52" stroke="#0284c7" stroke-width="2.5"/>
    <line x1="85" y1="90" x2="85" y2="128" stroke="#0284c7" stroke-width="2.5"/>
    <!-- C2 Bonds -->
    <line x1="135" y1="90" x2="172" y2="90" stroke="#0284c7" stroke-width="2.5"/>
    <line x1="135" y1="90" x2="135" y2="52" stroke="#0284c7" stroke-width="2.5"/>
    <line x1="135" y1="90" x2="135" y2="128" stroke="#0284c7" stroke-width="2.5"/>
    <!-- Atoms -->
    <circle cx="85" cy="90" r="14" fill="#ffedd5" stroke="#ea580c" stroke-width="2"/>
    <text x="85" y="95" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">C</text>
    <circle cx="135" cy="90" r="14" fill="#ffedd5" stroke="#ea580c" stroke-width="2"/>
    <text x="135" y="95" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">C</text>
    <!-- H labels -->
    <text x="36" y="94" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="85" y="44" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="85" y="146" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="184" y="94" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="135" y="44" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="135" y="146" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="110" y="172" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="var(--text-main)" text-anchor="middle">Total: 7 Covalent Bonds (1 C−C, 6 C−H)</text>
  </g>

  <!-- Divider -->
  <line x1="245" y1="20" x2="245" y2="180" stroke="var(--toggle-border)" stroke-width="1.5" stroke-dasharray="4 2"/>

  <!-- Part B: NCERT Standard Electron Dot Structure (With H duplet circles!) -->
  <g transform="translate(260, 10)">
    <text x="140" y="22" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">NCERT Electron Dot Structure</text>
    <!-- Two Carbon Octet Shells (Dashed) -->
    <circle cx="110" cy="95" r="46" fill="rgba(252, 121, 23, 0.08)" stroke="#FC7917" stroke-width="1.8" stroke-dasharray="4 2"/>
    <circle cx="170" cy="95" r="46" fill="rgba(252, 121, 23, 0.08)" stroke="#FC7917" stroke-width="1.8" stroke-dasharray="4 2"/>
    
    <!-- 6 Hydrogen Duplet Circles (NCERT Standard!) -->
    <!-- Left H -->
    <circle cx="62" cy="95" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>
    <!-- Top H of C1 -->
    <circle cx="110" cy="46" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>
    <!-- Bottom H of C1 -->
    <circle cx="110" cy="144" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>
    <!-- Right H -->
    <circle cx="218" cy="95" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>
    <!-- Top H of C2 -->
    <circle cx="170" cy="46" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>
    <!-- Bottom H of C2 -->
    <circle cx="170" cy="144" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>

    <!-- Carbon Nucleus Labels -->
    <text x="104" y="99" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#c2410c">C</text>
    <text x="172" y="99" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#c2410c">C</text>

    <!-- H Nucleus Labels -->
    <text x="48" y="98" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1">H</text>
    <text x="110" y="34" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="110" y="162" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="232" y="98" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1">H</text>
    <text x="170" y="34" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="170" y="162" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>

    <!-- Central C-C shared electron pair -->
    <circle cx="140" cy="88" r="3.8" fill="#FC7917"/>
    <circle cx="140" cy="102" r="3.8" fill="#FC7917"/>

    <!-- 6 Shared pairs with H (1 orange dot from C, 1 blue dot from H) -->
    <!-- Left pair -->
    <circle cx="78" cy="95" r="3.5" fill="#FC7917"/><circle cx="70" cy="95" r="3.5" fill="#0284c7"/>
    <!-- Top-left pair -->
    <circle cx="110" cy="62" r="3.5" fill="#FC7917"/><circle cx="110" cy="54" r="3.5" fill="#0284c7"/>
    <!-- Bottom-left pair -->
    <circle cx="110" cy="128" r="3.5" fill="#FC7917"/><circle cx="110" cy="136" r="3.5" fill="#0284c7"/>
    <!-- Right pair -->
    <circle cx="202" cy="95" r="3.5" fill="#FC7917"/><circle cx="210" cy="95" r="3.5" fill="#0284c7"/>
    <!-- Top-right pair -->
    <circle cx="170" cy="62" r="3.5" fill="#FC7917"/><circle cx="170" cy="54" r="3.5" fill="#0284c7"/>
    <!-- Bottom-right pair -->
    <circle cx="170" cy="128" r="3.5" fill="#FC7917"/><circle cx="170" cy="136" r="3.5" fill="#0284c7"/>

    <!-- Bottom Caption -->
    <text x="140" y="182" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">Both C complete Octet (8e⁻); each H completes Duplet (2e⁻)</text>
  </g>
</svg>'''
    return card_wrap(svg, "Structure and Electron Dot of Ethane (C₂H₆)")

def get_svg_ethene():
    svg = '''<svg viewBox="0 0 560 200" width="100%" height="200" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="560" height="200" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Structure -->
  <g transform="translate(15, 10)">
    <text x="110" y="22" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#be185d" text-anchor="middle">Ethene (C=C Double Bond)</text>
    <!-- C=C Double Bond -->
    <line x1="85" y1="85" x2="135" y2="85" stroke="#be185d" stroke-width="3"/>
    <line x1="85" y1="95" x2="135" y2="95" stroke="#be185d" stroke-width="3"/>
    <!-- C-H angled bonds -->
    <line x1="85" y1="90" x2="52" y2="58" stroke="#be185d" stroke-width="2.5"/>
    <line x1="85" y1="90" x2="52" y2="122" stroke="#be185d" stroke-width="2.5"/>
    <line x1="135" y1="90" x2="168" y2="58" stroke="#be185d" stroke-width="2.5"/>
    <line x1="135" y1="90" x2="168" y2="122" stroke="#be185d" stroke-width="2.5"/>
    <!-- Atoms -->
    <circle cx="85" cy="90" r="14" fill="#fce4ec" stroke="#d81b60" stroke-width="2"/>
    <text x="85" y="95" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#9d174d" text-anchor="middle">C</text>
    <circle cx="135" cy="90" r="14" fill="#fce4ec" stroke="#d81b60" stroke-width="2"/>
    <text x="135" y="95" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#9d174d" text-anchor="middle">C</text>
    <!-- H -->
    <text x="42" y="52" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="42" y="132" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="178" y="52" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="178" y="132" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="110" y="172" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="var(--text-main)" text-anchor="middle">Total: 6 Covalent Bonds (1 C=C, 4 C−H)</text>
  </g>

  <!-- Divider -->
  <line x1="245" y1="20" x2="245" y2="180" stroke="var(--toggle-border)" stroke-width="1.5" stroke-dasharray="4 2"/>

  <!-- Dot Structure (With H duplets!) -->
  <g transform="translate(260, 10)">
    <text x="140" y="22" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">NCERT Electron Dot Structure</text>
    <!-- C1 & C2 Octet Shells -->
    <circle cx="110" cy="95" r="46" fill="rgba(216, 27, 96, 0.08)" stroke="#d81b60" stroke-width="1.8" stroke-dasharray="4 2"/>
    <circle cx="170" cy="95" r="46" fill="rgba(216, 27, 96, 0.08)" stroke="#d81b60" stroke-width="1.8" stroke-dasharray="4 2"/>
    
    <!-- 4 Hydrogen Duplet Shells -->
    <circle cx="68" cy="55" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>
    <circle cx="68" cy="135" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>
    <circle cx="212" cy="55" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>
    <circle cx="212" cy="135" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>

    <text x="104" y="99" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#9d174d">C</text>
    <text x="172" y="99" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#9d174d">C</text>
    
    <text x="54" y="52" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1">H</text>
    <text x="54" y="145" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1">H</text>
    <text x="226" y="52" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1">H</text>
    <text x="226" y="145" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1">H</text>

    <!-- Central 2 Shared Pairs (4 electrons) -->
    <circle cx="135" cy="86" r="3.8" fill="#FC7917"/><circle cx="145" cy="86" r="3.8" fill="#FC7917"/>
    <circle cx="135" cy="104" r="3.8" fill="#FC7917"/><circle cx="145" cy="104" r="3.8" fill="#FC7917"/>

    <!-- 4 C-H shared pairs -->
    <circle cx="84" cy="68" r="3.5" fill="#FC7917"/><circle cx="76" cy="62" r="3.5" fill="#0284c7"/>
    <circle cx="84" cy="122" r="3.5" fill="#FC7917"/><circle cx="76" cy="128" r="3.5" fill="#0284c7"/>
    <circle cx="196" cy="68" r="3.5" fill="#FC7917"/><circle cx="204" cy="62" r="3.5" fill="#0284c7"/>
    <circle cx="196" cy="122" r="3.5" fill="#FC7917"/><circle cx="204" cy="128" r="3.5" fill="#0284c7"/>

    <text x="140" y="182" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">2 Shared Pairs between Carbons = Double Bond</text>
  </g>
</svg>'''
    return card_wrap(svg, "Structure and Electron Dot of Ethene (C₂H₄)")

def get_svg_ethyne():
    svg = '''<svg viewBox="0 0 560 190" width="100%" height="190" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="560" height="190" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Structure -->
  <g transform="translate(15, 10)">
    <text x="110" y="22" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#7e22ce" text-anchor="middle">Ethyne (C≡C Triple Bond)</text>
    <!-- C#C Triple Bond -->
    <line x1="85" y1="83" x2="135" y2="83" stroke="#7e22ce" stroke-width="2.5"/>
    <line x1="85" y1="90" x2="135" y2="90" stroke="#7e22ce" stroke-width="2.5"/>
    <line x1="85" y1="97" x2="135" y2="97" stroke="#7e22ce" stroke-width="2.5"/>
    <!-- C-H linear bonds -->
    <line x1="85" y1="90" x2="45" y2="90" stroke="#7e22ce" stroke-width="2.5"/>
    <line x1="135" y1="90" x2="175" y2="90" stroke="#7e22ce" stroke-width="2.5"/>
    <!-- Atoms -->
    <circle cx="85" cy="90" r="14" fill="#f3e8ff" stroke="#7e22ce" stroke-width="2"/>
    <text x="85" y="95" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#6b21a8" text-anchor="middle">C</text>
    <circle cx="135" cy="90" r="14" fill="#f3e8ff" stroke="#7e22ce" stroke-width="2"/>
    <text x="135" y="95" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#6b21a8" text-anchor="middle">C</text>
    <text x="35" y="95" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="185" y="95" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">H</text>
    <text x="110" y="162" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="var(--text-main)" text-anchor="middle">Linear Structure: H − C ≡ C − H (5 Covalent Bonds)</text>
  </g>

  <!-- Divider -->
  <line x1="245" y1="20" x2="245" y2="170" stroke="var(--toggle-border)" stroke-width="1.5" stroke-dasharray="4 2"/>

  <!-- Dot Structure (With H duplets!) -->
  <g transform="translate(260, 10)">
    <text x="140" y="22" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#047857" text-anchor="middle">NCERT Electron Dot Structure</text>
    <!-- C1 & C2 Octet Shells -->
    <circle cx="110" cy="90" r="46" fill="rgba(147, 51, 234, 0.08)" stroke="#9333ea" stroke-width="1.8" stroke-dasharray="4 2"/>
    <circle cx="170" cy="90" r="46" fill="rgba(147, 51, 234, 0.08)" stroke="#9333ea" stroke-width="1.8" stroke-dasharray="4 2"/>
    
    <!-- 2 Hydrogen Duplet Shells -->
    <circle cx="62" cy="90" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>
    <circle cx="218" cy="90" r="22" fill="rgba(56, 189, 248, 0.12)" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="3 2"/>

    <text x="104" y="94" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#6b21a8">C</text>
    <text x="172" y="94" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#6b21a8">C</text>
    <text x="48" y="94" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1">H</text>
    <text x="232" y="94" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#0369a1">H</text>

    <!-- Central 3 Shared Pairs (6 electrons) -->
    <circle cx="135" cy="76" r="3.8" fill="#FC7917"/><circle cx="145" cy="76" r="3.8" fill="#FC7917"/>
    <circle cx="135" cy="90" r="3.8" fill="#FC7917"/><circle cx="145" cy="90" r="3.8" fill="#FC7917"/>
    <circle cx="135" cy="104" r="3.8" fill="#FC7917"/><circle cx="145" cy="104" r="3.8" fill="#FC7917"/>

    <!-- C-H pairs -->
    <circle cx="78" cy="90" r="3.5" fill="#FC7917"/><circle cx="70" cy="90" r="3.5" fill="#0284c7"/>
    <circle cx="202" cy="90" r="3.5" fill="#FC7917"/><circle cx="210" cy="90" r="3.5" fill="#0284c7"/>

    <text x="140" y="162" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">3 Shared Pairs between Carbons = Triple Bond</text>
  </g>
</svg>'''
    return card_wrap(svg, "Structure and Electron Dot of Ethyne (C₂H₂)")

def get_svg_isomers_butane():
    svg = '''<svg viewBox="0 0 620 180" width="100%" height="180" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="620" height="180" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Isomer 1: n-Butane -->
  <g transform="translate(15, 10)">
    <rect width="280" height="160" rx="8" fill="rgba(2, 132, 199, 0.04)" stroke="#0284c7" stroke-width="1"/>
    <text x="140" y="25" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#0369a1" text-anchor="middle">n-Butane (Straight Chain)</text>
    <!-- Backbone -->
    <line x1="50" y1="80" x2="230" y2="80" stroke="#0284c7" stroke-width="3"/>
    <!-- 4 Carbons -->
    <circle cx="50" cy="80" r="14" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
    <text x="50" y="85" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">C1</text>
    <circle cx="110" cy="80" r="14" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
    <text x="110" y="85" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">C2</text>
    <circle cx="170" cy="80" r="14" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
    <text x="170" y="85" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">C3</text>
    <circle cx="230" cy="80" r="14" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
    <text x="230" y="85" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">C4</text>
    <!-- Details -->
    <text x="140" y="125" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">Condensed: CH₃ − CH₂ − CH₂ − CH₃</text>
    <text x="140" y="145" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="#047857" text-anchor="middle">Boiling Point: −0.5 °C | IUPAC: Butane</text>
  </g>

  <!-- Isomer 2: Isobutane (2-Methylpropane) -->
  <g transform="translate(315, 10)">
    <rect width="290" height="160" rx="8" fill="rgba(216, 27, 96, 0.04)" stroke="#d81b60" stroke-width="1"/>
    <text x="145" y="25" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#be185d" text-anchor="middle">Isobutane (Branched Chain)</text>
    <!-- Horizontal 3-carbon chain -->
    <line x1="65" y1="75" x2="225" y2="75" stroke="#d81b60" stroke-width="3"/>
    <!-- Vertical branch from middle C -->
    <line x1="145" y1="75" x2="145" y2="125" stroke="#d81b60" stroke-width="3"/>
    <!-- Carbons -->
    <circle cx="65" cy="75" r="13" fill="#fce4ec" stroke="#d81b60" stroke-width="2"/>
    <text x="65" y="80" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="700" fill="#be185d" text-anchor="middle">C1</text>
    <circle cx="145" cy="75" r="13" fill="#fce4ec" stroke="#d81b60" stroke-width="2"/>
    <text x="145" y="80" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="700" fill="#be185d" text-anchor="middle">C2</text>
    <circle cx="225" cy="75" r="13" fill="#fce4ec" stroke="#d81b60" stroke-width="2"/>
    <text x="225" y="80" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="700" fill="#be185d" text-anchor="middle">C3</text>
    <circle cx="145" cy="125" r="13" fill="#ffedd5" stroke="#ea580c" stroke-width="2"/>
    <text x="145" y="130" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#c2410c" text-anchor="middle">CH₃</text>
    <!-- Details -->
    <text x="145" y="150" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="#047857" text-anchor="middle">IUPAC: 2-Methylpropane (b.p. −11.7 °C)</text>
  </g>
</svg>'''
    return card_wrap(svg, "The 2 Structural Isomers of Butane (C₄H₁₀)")

def get_svg_isomers_pentane():
    svg = '''<svg viewBox="0 0 680 180" width="100%" height="180" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="680" height="180" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Isomer 1: n-Pentane -->
  <g transform="translate(10, 10)">
    <rect width="210" height="160" rx="8" fill="rgba(2, 132, 199, 0.04)" stroke="#0284c7" stroke-width="1"/>
    <text x="105" y="24" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0369a1" text-anchor="middle">1. n-Pentane (Pentane)</text>
    <line x1="25" y1="75" x2="185" y2="75" stroke="#0284c7" stroke-width="2.5"/>
    <circle cx="25" cy="75" r="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <circle cx="65" cy="75" r="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <circle cx="105" cy="75" r="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <circle cx="145" cy="75" r="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <circle cx="185" cy="75" r="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
    <text x="105" y="115" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="var(--text-main)" text-anchor="middle">CH₃-(CH₂)₃-CH₃</text>
    <text x="105" y="145" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="#047857" text-anchor="middle">Straight Chain (b.p. 36 °C)</text>
  </g>

  <!-- Isomer 2: Isopentane (2-Methylbutane) -->
  <g transform="translate(235, 10)">
    <rect width="210" height="160" rx="8" fill="rgba(16, 185, 129, 0.04)" stroke="#10b981" stroke-width="1"/>
    <text x="105" y="24" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">2. Isopentane (2-Methylbutane)</text>
    <line x1="30" y1="70" x2="170" y2="70" stroke="#10b981" stroke-width="2.5"/>
    <line x1="75" y1="70" x2="75" y2="115" stroke="#10b981" stroke-width="2.5"/>
    <circle cx="30" cy="70" r="10" fill="#d1fae5" stroke="#10b981" stroke-width="1.5"/>
    <circle cx="75" cy="70" r="10" fill="#d1fae5" stroke="#10b981" stroke-width="1.5"/>
    <circle cx="120" cy="70" r="10" fill="#d1fae5" stroke="#10b981" stroke-width="1.5"/>
    <circle cx="165" cy="70" r="10" fill="#d1fae5" stroke="#10b981" stroke-width="1.5"/>
    <circle cx="75" cy="115" r="10" fill="#fef08a" stroke="#ca8a04" stroke-width="1.5"/>
    <text x="75" y="119" font-family="'Segoe UI', sans-serif" font-size="8" font-weight="700" fill="#854d0e" text-anchor="middle">CH₃</text>
    <text x="105" y="145" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="#047857" text-anchor="middle">1 Branch (b.p. 28 °C)</text>
  </g>

  <!-- Isomer 3: Neopentane (2,2-Dimethylpropane) -->
  <g transform="translate(460, 10)">
    <rect width="210" height="160" rx="8" fill="rgba(216, 27, 96, 0.04)" stroke="#d81b60" stroke-width="1"/>
    <text x="105" y="24" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#be185d" text-anchor="middle">3. Neopentane (2,2-Dimethylpropane)</text>
    <line x1="45" y1="80" x2="165" y2="80" stroke="#d81b60" stroke-width="2.5"/>
    <line x1="105" y1="40" x2="105" y2="120" stroke="#d81b60" stroke-width="2.5"/>
    <circle cx="105" cy="80" r="11" fill="#fce4ec" stroke="#d81b60" stroke-width="2"/>
    <text x="105" y="84" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#be185d" text-anchor="middle">C</text>
    <circle cx="45" cy="80" r="10" fill="#ffedd5" stroke="#ea580c" stroke-width="1.5"/>
    <circle cx="165" cy="80" r="10" fill="#ffedd5" stroke="#ea580c" stroke-width="1.5"/>
    <circle cx="105" cy="40" r="10" fill="#ffedd5" stroke="#ea580c" stroke-width="1.5"/>
    <circle cx="105" cy="120" r="10" fill="#ffedd5" stroke="#ea580c" stroke-width="1.5"/>
    <text x="105" y="145" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="#be185d" text-anchor="middle">Highly Spherical (b.p. 9.5 °C)</text>
  </g>
</svg>'''
    return card_wrap(svg, "The 3 Structural Isomers of Pentane (C₅H₁₂)")

def get_svg_cyclic():
    svg = '''<svg viewBox="0 0 680 230" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="680" height="230" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Sub-panel 1: Cyclohexane (Saturated C6H12) -->
  <g transform="translate(20, 15)">
    <rect width="310" height="200" rx="8" fill="rgba(56, 189, 248, 0.04)" stroke="#38bdf8" stroke-width="1"/>
    <text x="155" y="26" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#0284c7" text-anchor="middle">Cyclohexane (C₆H₁₂) - Saturated Ring</text>
    <!-- Hexagon Ring -->
    <polygon points="155,50 215,82 215,148 155,180 95,148 95,82" fill="none" stroke="#0284c7" stroke-width="3"/>
    <!-- 6 CH2 Nodes -->
    <circle cx="155" cy="50" r="13" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
    <text x="155" y="54" font-family="'Segoe UI', sans-serif" font-size="9" font-weight="700" fill="#0369a1" text-anchor="middle">CH₂</text>
    <circle cx="215" cy="82" r="13" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
    <text x="215" y="86" font-family="'Segoe UI', sans-serif" font-size="9" font-weight="700" fill="#0369a1" text-anchor="middle">CH₂</text>
    <circle cx="215" cy="148" r="13" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
    <text x="215" y="152" font-family="'Segoe UI', sans-serif" font-size="9" font-weight="700" fill="#0369a1" text-anchor="middle">CH₂</text>
    <circle cx="155" cy="180" r="13" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
    <text x="155" y="184" font-family="'Segoe UI', sans-serif" font-size="9" font-weight="700" fill="#0369a1" text-anchor="middle">CH₂</text>
    <circle cx="95" cy="148" r="13" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
    <text x="95" y="152" font-family="'Segoe UI', sans-serif" font-size="9" font-weight="700" fill="#0369a1" text-anchor="middle">CH₂</text>
    <circle cx="95" cy="82" r="13" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>
    <text x="95" y="86" font-family="'Segoe UI', sans-serif" font-size="9" font-weight="700" fill="#0369a1" text-anchor="middle">CH₂</text>
    
    <text x="155" y="112" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="700" fill="#0369a1" text-anchor="middle">All Single C − C Bonds</text>
  </g>

  <!-- Sub-panel 2: Benzene (Unsaturated C6H6) -->
  <g transform="translate(350, 15)">
    <rect width="310" height="200" rx="8" fill="rgba(216, 27, 96, 0.04)" stroke="#d81b60" stroke-width="1"/>
    <text x="155" y="26" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#be185d" text-anchor="middle">Benzene (C₆H₆) - Unsaturated Aromatic</text>
    <!-- Outer Hexagon -->
    <polygon points="155,50 215,82 215,148 155,180 95,148 95,82" fill="none" stroke="#d81b60" stroke-width="3"/>
    <!-- 3 Alternating Double Bonds inside -->
    <line x1="150" y1="62" x2="200" y2="88" stroke="#d81b60" stroke-width="2.5"/>
    <line x1="205" y1="144" x2="155" y2="170" stroke="#d81b60" stroke-width="2.5"/>
    <line x1="105" y1="142" x2="105" y2="88" stroke="#d81b60" stroke-width="2.5"/>
    <!-- 6 CH Nodes -->
    <circle cx="155" cy="50" r="12" fill="#fce4ec" stroke="#d81b60" stroke-width="1.8"/>
    <text x="155" y="54" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700" fill="#be185d" text-anchor="middle">CH</text>
    <circle cx="215" cy="82" r="12" fill="#fce4ec" stroke="#d81b60" stroke-width="1.8"/>
    <text x="215" y="86" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700" fill="#be185d" text-anchor="middle">CH</text>
    <circle cx="215" cy="148" r="12" fill="#fce4ec" stroke="#d81b60" stroke-width="1.8"/>
    <text x="215" y="152" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700" fill="#be185d" text-anchor="middle">CH</text>
    <circle cx="155" cy="180" r="12" fill="#fce4ec" stroke="#d81b60" stroke-width="1.8"/>
    <text x="155" y="184" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700" fill="#be185d" text-anchor="middle">CH</text>
    <circle cx="95" cy="148" r="12" fill="#fce4ec" stroke="#d81b60" stroke-width="1.8"/>
    <text x="95" y="152" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700" fill="#be185d" text-anchor="middle">CH</text>
    <circle cx="95" cy="82" r="12" fill="#fce4ec" stroke="#d81b60" stroke-width="1.8"/>
    <text x="95" y="86" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700" fill="#be185d" text-anchor="middle">CH</text>

    <text x="155" y="112" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="700" fill="#be185d" text-anchor="middle">Alternating Double Bonds</text>
  </g>
</svg>'''
    return card_wrap(svg, "Cyclic Hydrocarbons: Cyclohexane (Saturated) vs Benzene (Unsaturated)")

def get_svg_functional_groups():
    svg = '''<svg viewBox="0 0 760 250" width="100%" height="250" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="760" height="250" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  
  <!-- Group 1: Alcohol -->
  <g transform="translate(15, 15)">
    <rect width="135" height="220" rx="8" fill="rgba(56, 189, 248, 0.05)" stroke="#38bdf8" stroke-width="1.2"/>
    <text x="67" y="24" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0284c7" text-anchor="middle">ALCOHOL</text>
    <text x="67" y="42" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600" fill="var(--text-sub)" text-anchor="middle">Suffix: −ol</text>
    <!-- Structure: -O-H -->
    <line x1="28" y1="95" x2="60" y2="95" stroke="#0284c7" stroke-width="3"/>
    <line x1="74" y1="95" x2="105" y2="95" stroke="#0284c7" stroke-width="3"/>
    <text x="67" y="101" font-family="'Segoe UI', sans-serif" font-size="18" font-weight="800" fill="#ef4444" text-anchor="middle">O</text>
    <text x="114" y="101" font-family="'Segoe UI', sans-serif" font-size="18" font-weight="800" fill="#0284c7" text-anchor="middle">H</text>
    <!-- Example -->
    <text x="67" y="160" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="700" fill="var(--text-main)" text-anchor="middle">CH₃CH₂OH</text>
    <text x="67" y="180" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="#047857" text-anchor="middle">Ethanol</text>
  </g>

  <!-- Group 2: Aldehyde -->
  <g transform="translate(165, 15)">
    <rect width="135" height="220" rx="8" fill="rgba(245, 158, 11, 0.05)" stroke="#f59e0b" stroke-width="1.2"/>
    <text x="67" y="24" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#d97706" text-anchor="middle">ALDEHYDE</text>
    <text x="67" y="42" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600" fill="var(--text-sub)" text-anchor="middle">Suffix: −al</text>
    <!-- Structure: -C(=O)H -->
    <line x1="25" y1="105" x2="55" y2="105" stroke="#d97706" stroke-width="2.5"/>
    <text x="65" y="111" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="800" fill="#ea580c" text-anchor="middle">C</text>
    <!-- Double bond to O -->
    <line x1="62" y1="92" x2="62" y2="68" stroke="#ef4444" stroke-width="2"/>
    <line x1="68" y1="92" x2="68" y2="68" stroke="#ef4444" stroke-width="2"/>
    <text x="65" y="63" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="800" fill="#ef4444" text-anchor="middle">O</text>
    <!-- Single bond to H -->
    <line x1="77" y1="105" x2="100" y2="105" stroke="#d97706" stroke-width="2.5"/>
    <text x="108" y="111" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="800" fill="#0284c7" text-anchor="middle">H</text>
    <!-- Example -->
    <text x="67" y="160" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="700" fill="var(--text-main)" text-anchor="middle">CH₃CHO</text>
    <text x="67" y="180" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="#047857" text-anchor="middle">Ethanal</text>
  </g>

  <!-- Group 3: Ketone -->
  <g transform="translate(315, 15)">
    <rect width="135" height="220" rx="8" fill="rgba(216, 27, 96, 0.05)" stroke="#d81b60" stroke-width="1.2"/>
    <text x="67" y="24" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#be185d" text-anchor="middle">KETONE</text>
    <text x="67" y="42" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600" fill="var(--text-sub)" text-anchor="middle">Suffix: −one</text>
    <!-- Structure: -C(=O)- -->
    <line x1="25" y1="105" x2="55" y2="105" stroke="#be185d" stroke-width="2.5"/>
    <text x="67" y="111" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="800" fill="#ea580c" text-anchor="middle">C</text>
    <line x1="79" y1="105" x2="110" y2="105" stroke="#be185d" stroke-width="2.5"/>
    <!-- Double bond to O -->
    <line x1="64" y1="92" x2="64" y2="68" stroke="#ef4444" stroke-width="2"/>
    <line x1="70" y1="92" x2="70" y2="68" stroke="#ef4444" stroke-width="2"/>
    <text x="67" y="63" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="800" fill="#ef4444" text-anchor="middle">O</text>
    <!-- Example -->
    <text x="67" y="160" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="700" fill="var(--text-main)" text-anchor="middle">CH₃COCH₃</text>
    <text x="67" y="180" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="#047857" text-anchor="middle">Propanone</text>
  </g>

  <!-- Group 4: Carboxylic Acid -->
  <g transform="translate(465, 15)">
    <rect width="140" height="220" rx="8" fill="rgba(147, 51, 234, 0.05)" stroke="#9333ea" stroke-width="1.2"/>
    <text x="70" y="24" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="700" fill="#7e22ce" text-anchor="middle">CARBOXYLIC ACID</text>
    <text x="70" y="42" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600" fill="var(--text-sub)" text-anchor="middle">Suffix: −oic acid</text>
    <!-- Structure: -C(=O)OH -->
    <line x1="22" y1="105" x2="52" y2="105" stroke="#7e22ce" stroke-width="2.5"/>
    <text x="60" y="111" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="800" fill="#ea580c" text-anchor="middle">C</text>
    <!-- Double bond O -->
    <line x1="57" y1="92" x2="57" y2="68" stroke="#ef4444" stroke-width="2"/>
    <line x1="63" y1="92" x2="63" y2="68" stroke="#ef4444" stroke-width="2"/>
    <text x="60" y="63" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="800" fill="#ef4444" text-anchor="middle">O</text>
    <!-- Single bond O-H -->
    <line x1="72" y1="105" x2="92" y2="105" stroke="#7e22ce" stroke-width="2.5"/>
    <text x="100" y="111" font-family="'Segoe UI', sans-serif" font-size="15" font-weight="800" fill="#ef4444" text-anchor="middle">O</text>
    <text x="118" y="111" font-family="'Segoe UI', sans-serif" font-size="15" font-weight="800" fill="#0284c7" text-anchor="middle">H</text>
    <!-- Example -->
    <text x="70" y="160" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="700" fill="var(--text-main)" text-anchor="middle">CH₃COOH</text>
    <text x="70" y="180" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="#047857" text-anchor="middle">Ethanoic Acid</text>
  </g>

  <!-- Group 5: Haloalkane -->
  <g transform="translate(620, 15)">
    <rect width="125" height="220" rx="8" fill="rgba(16, 185, 129, 0.05)" stroke="#10b981" stroke-width="1.2"/>
    <text x="62" y="24" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#047857" text-anchor="middle">HALOALKANE</text>
    <text x="62" y="42" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600" fill="var(--text-sub)" text-anchor="middle">Prefix: Chloro− / Bromo−</text>
    <!-- Structure: -X -->
    <line x1="28" y1="95" x2="68" y2="95" stroke="#10b981" stroke-width="3"/>
    <text x="82" y="101" font-family="'Segoe UI', sans-serif" font-size="18" font-weight="800" fill="#047857" text-anchor="middle">X</text>
    <text x="62" y="125" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600" fill="var(--text-sub)" text-anchor="middle">(X = −Cl, −Br, −I)</text>
    <!-- Example -->
    <text x="62" y="160" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="700" fill="var(--text-main)" text-anchor="middle">CH₃CH₂Cl</text>
    <text x="62" y="180" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="#047857" text-anchor="middle">Chloroethane</text>
  </g>
</svg>'''
    return card_wrap(svg, "The Primary Functional Groups in Class 10 Chemistry")

def get_svg_soap_molecule():
    svg = '''<svg viewBox="0 0 620 150" width="100%" height="150" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="620" height="150" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Zig-zag Hydrophobic Tail -->
  <polyline points="40,75 60,55 80,75 100,55 120,75 140,55 160,75 180,55 200,75 220,55 240,75 260,55 280,75 300,55 320,75 340,55 360,75 380,55 400,75 420,55 440,75" fill="none" stroke="#FC7917" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Hydrophilic Head (Polar COO- Na+) -->
  <line x1="440" y1="75" x2="490" y2="75" stroke="#0284c7" stroke-width="3"/>
  <circle cx="515" cy="75" r="24" fill="#0284c7" stroke="#0369a1" stroke-width="2.5"/>
  <text x="515" y="70" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="800" fill="#ffffff" text-anchor="middle">COO−</text>
  <text x="515" y="85" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="800" fill="#fde047" text-anchor="middle">Na⁺</text>
  
  <!-- Labels & Brackets -->
  <text x="240" y="115" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#ea580c" text-anchor="middle">HYDROPHOBIC TAIL (Long Hydrocarbon Chain, e.g. −C₁₇H₃₅)</text>
  <text x="240" y="132" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-sub)" text-anchor="middle">• Water-repelling • Oil-soluble (interacts with grease/dirt)</text>
  <text x="515" y="115" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="700" fill="#0284c7" text-anchor="middle">HYDROPHILIC HEAD</text>
  <text x="515" y="132" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-sub)" text-anchor="middle">• Water-loving • Polar Ionic</text>
</svg>'''
    return card_wrap(svg, "Anatomy of a Soap Molecule (e.g. Sodium Stearate)")

def get_svg_micelle():
    svg = '''<svg viewBox="0 0 380 340" width="100%" height="340" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="380" height="340" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <defs>
    <radialGradient id="oilGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ca8a04"/>
      <stop offset="100%" stop-color="#a16207"/>
    </radialGradient>
  </defs>
  <!-- Background water indicators -->
  <text x="40" y="40" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="#38bdf8">H₂O</text>
  <text x="320" y="50" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="#38bdf8">H₂O</text>
  <text x="40" y="290" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="#38bdf8">H₂O</text>
  <text x="320" y="290" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="600" fill="#38bdf8">H₂O</text>

  <!-- Central Oily Dirt Droplet -->
  <circle cx="190" cy="160" r="42" fill="url(#oilGrad)" stroke="#78350f" stroke-width="2"/>
  <text x="190" y="156" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="800" fill="#ffffff" text-anchor="middle">OILY DIRT</text>
  <text x="190" y="172" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#fef08a" text-anchor="middle">DROPLET</text>

  <!-- Radiating Soap Molecules around the dirt droplet -->
  <!-- 0 deg -->
  <polyline points="232,160 250,154 265,166 280,160" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="295" cy="160" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="295" y="163" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 30 deg -->
  <polyline points="226,181 242,183 254,197 268,198" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="281" cy="206" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="281" y="209" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 60 deg -->
  <polyline points="211,196 222,210 228,226 238,238" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="245" cy="252" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="245" y="255" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 90 deg -->
  <polyline points="190,202 184,220 196,235 190,250" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="190" cy="265" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="190" y="268" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 120 deg -->
  <polyline points="169,196 158,210 152,226 142,238" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="135" cy="252" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="135" y="255" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 150 deg -->
  <polyline points="154,181 138,183 126,197 112,198" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="99" cy="206" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="99" y="209" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 180 deg -->
  <polyline points="148,160 130,154 115,166 100,160" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="85" cy="160" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="85" y="163" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 210 deg -->
  <polyline points="154,139 138,137 126,123 112,122" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="99" cy="114" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="99" y="117" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 240 deg -->
  <polyline points="169,124 158,110 152,94 142,82" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="135" cy="68" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="135" y="71" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 270 deg -->
  <polyline points="190,118 184,100 196,85 190,70" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="190" cy="55" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="190" y="58" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 300 deg -->
  <polyline points="211,124 222,110 228,94 238,82" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="245" cy="68" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="245" y="71" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- 330 deg -->
  <polyline points="226,139 242,137 254,123 268,122" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <circle cx="281" cy="114" r="11" fill="#0284c7" stroke="#fff" stroke-width="1.5"/>
  <text x="281" y="117" font-size="9" font-weight="800" fill="#fff" text-anchor="middle">−</text>

  <!-- Caption -->
  <text x="190" y="305" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="700" fill="#0284c7" text-anchor="middle">Ion-Ion Repulsion between negative heads prevents micelle coalescence</text>
  <text x="190" y="322" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="600" fill="var(--text-main)" text-anchor="middle">Forming a stable emulsion that is easily rinsed away with water</text>
</svg>'''
    return card_wrap(svg, "Cross-Section of a Soap Micelle Trapping Grease")

def get_svg_reaction_chart():
    svg = '''<svg viewBox="0 0 680 300" width="100%" height="300" xmlns="http://www.w3.org/2000/svg" class="chem-svg">
  <rect width="680" height="300" rx="10" fill="var(--paper-bg)" stroke="var(--toggle-border)" stroke-width="1.5"/>
  <!-- Central Box 1: Ethanol -->
  <g transform="translate(40, 90)">
    <rect width="180" height="90" rx="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>
    <text x="90" y="35" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="800" fill="#0369a1" text-anchor="middle">ETHANOL</text>
    <text x="90" y="58" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#0284c7" text-anchor="middle">C₂H₅OH</text>
    <text x="90" y="78" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600" fill="var(--text-sub)" text-anchor="middle">Neutral to Litmus</text>
  </g>

  <!-- Central Box 2: Ethanoic Acid -->
  <g transform="translate(460, 90)">
    <rect width="180" height="90" rx="10" fill="#fce4ec" stroke="#d81b60" stroke-width="2.5"/>
    <text x="90" y="35" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="800" fill="#be185d" text-anchor="middle">ETHANOIC ACID</text>
    <text x="90" y="58" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="700" fill="#d81b60" text-anchor="middle">CH₃COOH</text>
    <text x="90" y="78" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="600" fill="var(--text-sub)" text-anchor="middle">Turns Blue Litmus Red</text>
  </g>

  <!-- Central Reaction 1: Oxidation Arrow -->
  <line x1="220" y1="120" x2="455" y2="120" stroke="#10b981" stroke-width="3"/>
  <polygon points="455,120 445,115 445,125" fill="#10b981"/>
  <text x="340" y="110" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="800" fill="#047857" text-anchor="middle">OXIDATION</text>
  <text x="340" y="140" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="700" fill="#047857" text-anchor="middle">Alk. KMnO₄ + Δ OR Acid. K₂Cr₂O₇ + Δ</text>

  <!-- Bottom Reaction: Esterification & Saponification -->
  <path d="M 130,180 L 130,230 L 340,230 L 550,230 L 550,180" fill="none" stroke="#FC7917" stroke-width="2.5"/>
  <!-- Middle Box for Ester -->
  <rect x="250" y="210" width="180" height="65" rx="8" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
  <text x="340" y="232" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="800" fill="#ea580c" text-anchor="middle">ETHYL ETHANOATE (Ester)</text>
  <text x="340" y="250" font-family="'Segoe UI', sans-serif" font-size="10.5" font-weight="700" fill="#c2410c" text-anchor="middle">CH₃COOC₂H₅ (Sweet Fruity Smell)</text>
  <text x="340" y="265" font-family="'Segoe UI', sans-serif" font-size="9" font-weight="600" fill="#78350f" text-anchor="middle">+ NaOH → Saponification (Soap + C₂H₅OH)</text>

  <!-- Top Reactions -->
  <!-- Top Left: Ethanol Dehydration -->
  <line x1="130" y1="90" x2="130" y2="35" stroke="#0284c7" stroke-width="2.5"/>
  <polygon points="130,35 125,45 135,45" fill="#0284c7"/>
  <rect x="40" y="15" width="180" height="40" rx="6" fill="#f0fdf4" stroke="#16a34a" stroke-width="1.5"/>
  <text x="130" y="32" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#15803d" text-anchor="middle">Hot Conc. H₂SO₄ (443 K)</text>
  <text x="130" y="46" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="800" fill="#166534" text-anchor="middle">→ Ethene (CH₂=CH₂) + H₂O</text>

  <!-- Top Right: Ethanoic Acid Carbonate Reaction -->
  <line x1="550" y1="90" x2="550" y2="35" stroke="#d81b60" stroke-width="2.5"/>
  <polygon points="550,35 545,45 555,45" fill="#d81b60"/>
  <rect x="450" y="15" width="200" height="40" rx="6" fill="#fef2f2" stroke="#ef4444" stroke-width="1.5"/>
  <text x="550" y="32" font-family="'Segoe UI', sans-serif" font-size="10" font-weight="700" fill="#b91c1c" text-anchor="middle">+ NaHCO₃ / Na₂CO₃</text>
  <text x="550" y="46" font-family="'Segoe UI', sans-serif" font-size="11" font-weight="800" fill="#991b1b" text-anchor="middle">→ CH₃COONa + H₂O + CO₂↑ (Brisk)</text>
</svg>'''
    return card_wrap(svg, "Master Reaction Roadmap: Interconversions of Ethanol & Ethanoic Acid")
