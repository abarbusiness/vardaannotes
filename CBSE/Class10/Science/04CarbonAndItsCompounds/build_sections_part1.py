"""
build_sections_part1.py - Sections 1 to 5 of Chapter 4
"""
import make_svgs

def get_sections_1_to_5():
    html = r'''
        <!-- ========================================== -->
        <!-- SECTION 1: INTRODUCTION & OCCURRENCE       -->
        <!-- ========================================== -->
        <h2>1. Introduction: The Element of Life</h2>
        <p>Carbon is a non-metal belonging to <strong>Group 14</strong> and <strong>Period 2</strong> of the Modern Periodic Table. Its chemical symbol is <strong>C</strong>, with atomic number $Z = 6$ and mass number $A = 12$. The electronic configuration of carbon is <strong>K(2), L(4)</strong>.</p>
        <p>Although carbon constitutes an extremely tiny fraction of the Earth's total mass, its compounds form the fundamental basis of all living organisms, food, textiles, medicines, fuels, plastics, paper, and polymers.</p>

        <div class="activity-box"><span class="activity-label">Activity 4.1: Things Made of Carbon</span>
            <p><strong>Observation:</strong> If we classify items used daily (food, medicines, clothes, books, plastics, candles), almost all organic substances char or blacken on heating, releasing <strong>Carbon Dioxide ($CO_2$)</strong> gas. This gas turns lime water milky, confirming the presence of carbon.</p>
            <div class="formula-badge">Carbon-containing compound + Heat/Air &rarr; CO<sub>2</sub> + H<sub>2</sub>O + Heat/Light</div>
        </div>

        <div class="vardaan-table-container">
            <table class="vardaan-table">
                <thead>
                    <tr>
                        <th style="width: 35%;">Reservoir</th>
                        <th style="width: 25%;">Percentage Presence</th>
                        <th style="width: 40%;">Primary Natural Forms</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><strong>Earth's Crust</strong></td>
                        <td><strong>0.02% only</strong></td>
                        <td>Minerals like Carbonates ($CaCO_3$), Bicarbonates, Coal, and Petroleum.</td>
                    </tr>
                    <tr>
                        <td><strong>Atmosphere</strong></td>
                        <td><strong>0.03% only</strong></td>
                        <td>Carbon Dioxide ($CO_2$) gas utilized in Photosynthesis.</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- ========================================== -->
        <!-- SECTION 2: BONDING IN CARBON               -->
        <!-- ========================================== -->
        <h2>2. Bonding in Carbon: The Covalent Bond</h2>
        <p>In Chapter 3, we studied ionic bonds formed by complete electron transfer. Why does carbon not form ionic bonds? Let us analyze the atomic structure of Carbon ($Z = 6$):</p>

        <div class="blue-box"><span class="box-label">Board Core Concept</span>
            <h3>The C4+ and C4- Energy Dilemma (Why Carbon Cannot Form Ionic Bonds)</h3>
            <p>To attain the stable octet of the nearest noble gas (Neon: 2, 8 or Helium: 2), carbon would need to either gain 4 electrons or lose 4 electrons:</p>
            <ol>
                <li><strong>Case I: If Carbon gains 4 electrons to form $C^{4-}$ anion:</strong><br>
                A carbon nucleus has only <strong>6 protons</strong> ($+6$ charge). It would be energetically impossible and unstable for a nucleus with only 6 protons to hold on to <strong>10 electrons</strong> (4 extra electrons). Inter-electronic repulsions would blow the anion apart.</li>
                <li><strong>Case II: If Carbon loses 4 electrons to form $C^{4+}$ cation:</strong><br>
                Removing one electron after another requires huge ionization energy. To remove 4 electrons from a tiny atom leaves a bare cation with 6 protons holding just 2 electrons, which requires an immense, prohibitive amount of energy not available in ordinary chemical reactions.</li>
            </ol>
            <div class="formula-badge">Conclusion: Carbon OVERCOMES this problem by SHARING its valence electrons with other atoms of carbon or other elements!</div>
        </div>

        <div class="green-box"><span class="box-label">Definition &amp; Characteristics</span>
            <h3>What is a Covalent Bond?</h3>
            <p>A chemical bond formed between two atoms by the <strong>mutual sharing of electron pairs</strong> so that both atoms achieve a completely filled, stable noble gas outer electronic configuration is called a <strong>Covalent Bond</strong>.</p>
            
            <p><strong>Physical Properties of Covalent Compounds (Comparison with Ionic):</strong></p>
            <ul>
                <li><strong>Low Melting &amp; Boiling Points:</strong> Inside a covalent molecule, the atoms are bound by strong covalent bonds. However, the <strong>intermolecular forces (van der Waals forces)</strong> between separate molecules are very weak. A small amount of thermal energy easily overcomes these intermolecular attractions.</li>
                <li><strong>Poor Conductors of Electricity:</strong> In covalent compounds, valence electrons are held as shared pairs localized between atoms. <strong>No free electrons or charged ions</strong> are formed. Hence, carbon compounds cannot conduct electricity in solid, molten, or aqueous states.</li>
            </ul>
        </div>

        <div class="vardaan-table-container">
            <table class="vardaan-table">
                <thead>
                    <tr>
                        <th>Compound</th>
                        <th>Molecular Formula</th>
                        <th>Melting Point (K)</th>
                        <th>Boiling Point (K)</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><strong>Acetic Acid</strong> (Ethanoic Acid)</td>
                        <td>$CH_3COOH$</td>
                        <td>290 K ($17^\circ\\text{C}$)</td>
                        <td>391 K ($118^\circ\\text{C}$)</td>
                    </tr>
                    <tr>
                        <td><strong>Chloroform</strong></td>
                        <td>$CHCl_3$</td>
                        <td>209 K (&minus;$64^\circ\\text{C}$)</td>
                        <td>334 K ($61^\circ\\text{C}$)</td>
                    </tr>
                    <tr>
                        <td><strong>Ethanol</strong> (Alcohol)</td>
                        <td>$CH_3CH_2OH$</td>
                        <td>156 K (&minus;$117^\circ\\text{C}$)</td>
                        <td>351 K ($78^\circ\\text{C}$)</td>
                    </tr>
                    <tr>
                        <td><strong>Methane</strong></td>
                        <td>$CH_4$</td>
                        <td>90 K (&minus;$183^\circ\\text{C}$)</td>
                        <td>111 K (&minus;$162^\circ\\text{C}$)</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- ========================================== -->
        <!-- SECTION 3: ELECTRON DOT STRUCTURES         -->
        <!-- ========================================== -->
        <h2>3. Step-by-Step Covalent Bonding &amp; Electron Dot Structures (Lewis Structures)</h2>
        <p>In electron dot structures, only the <strong>valence shell electrons</strong> are depicted using dots (&bull;) or crosses (&times;). Let us study all molecules tested by CBSE:</p>

        <h3>A. Diatomic Homo-atomic Molecules</h3>
        <p><strong>1. Hydrogen Molecule ($H_2$):</strong> Hydrogen has $Z = 1$ (1 electron in K shell). To attain the stable duplet of Helium ($1s^2$), two hydrogen atoms share 1 electron pair, forming a <strong>single covalent bond</strong> ($H - H$).</p>
        __SVG_H2__

        <p><strong>2. Chlorine Molecule ($Cl_2$):</strong> Chlorine has $Z = 17$ ($2, 8, 7$). Each chlorine atom contributes 1 electron to share a single pair, completing its Argon octet ($2, 8, 8$).</p>
        __SVG_CL2__

        <p><strong>3. Oxygen Molecule ($O_2$):</strong> Oxygen has $Z = 8$ ($2, 6$). Each oxygen atom requires 2 more electrons to attain Neon configuration. They contribute 2 electrons each to share <strong>two electron pairs</strong>, forming a <strong>double covalent bond</strong> ($O = O$).</p>
        __SVG_O2__

        <p><strong>4. Nitrogen Molecule ($N_2$):</strong> Nitrogen has $Z = 7$ ($2, 5$). Each nitrogen requires 3 electrons. Both atoms share <strong>three electron pairs</strong>, forming a highly stable, inert <strong>triple covalent bond</strong> ($N \\equiv N$).</p>
        __SVG_N2__

        <h3>B. Polyatomic Molecules</h3>
        <p><strong>5. Water Molecule ($H_2O$):</strong> The central Oxygen atom ($2, 6$) shares 1 electron pair with each of the two Hydrogen atoms, leaving <strong>two unshared lone pairs</strong> on the oxygen atom.</p>
        __SVG_H2O__

        <p><strong>6. Ammonia Molecule ($NH_3$):</strong> Nitrogen ($2, 5$) shares 3 valence electrons with three Hydrogen atoms, forming three single $N - H$ bonds while retaining <strong>one lone pair</strong>.</p>
        __SVG_NH3__

        <p><strong>7. Methane ($CH_4$):</strong> Methane is the major component of Biogas and Compressed Natural Gas (CNG). Carbon ($2, 4$) shares its 4 valence electrons with 4 Hydrogen atoms, completing its octet and forming 4 single $C - H$ bonds in a tetrahedral geometry.</p>
        __SVG_CH4__

        <p><strong>8. Carbon Dioxide ($CO_2$):</strong> In $CO_2$, the central carbon atom shares two electron pairs with each oxygen atom, establishing a linear $O = C = O$ structure with two double bonds.</p>
        __SVG_CO2__

        <p><strong>9. Sulphur Molecule ($S_8$):</strong> Sulphur has $Z = 16$ ($2, 8, 6$). Eight sulphur atoms join together in a closed puckered <strong>"Crown" ring</strong> where each sulphur atom forms single covalent bonds with two adjacent sulphur atoms.</p>
        __SVG_S8__

        <!-- ========================================== -->
        <!-- SECTION 4: ALLOTROPES OF CARBON            -->
        <!-- ========================================== -->
        <h2>4. Allotropes of Carbon</h2>
        <p><strong>Allotropy:</strong> The phenomenon in which an element exists in two or more different physical forms having distinct physical properties but identical chemical properties is called allotropy.</p>
        
        __SVG_ALLOTROPES__

        <div class="vardaan-table-container">
            <table class="vardaan-table">
                <thead>
                    <tr>
                        <th style="width: 20%;">Property</th>
                        <th style="width: 28%;">Diamond</th>
                        <th style="width: 28%;">Graphite</th>
                        <th style="width: 24%;">Buckminsterfullerene ($C_{60}$)</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><strong>Structure &amp; Bonding</strong></td>
                        <td>Each Carbon is covalently bonded to <strong>four</strong> other carbon atoms in a rigid, compact 3D tetrahedral framework.</td>
                        <td>Each Carbon is bonded to <strong>three</strong> other carbon atoms in the same plane, forming flat hexagonal arrays arranged in parallel layers.</td>
                        <td>60 Carbon atoms arranged in a spherical soccer-ball shape consisting of <strong>20 hexagons</strong> and <strong>12 pentagons</strong>.</td>
                    </tr>
                    <tr>
                        <td><strong>Electrical Conductivity</strong></td>
                        <td><strong>Non-conductor</strong> of electricity. All 4 valence electrons are tightly locked in covalent bonds; no free electrons.</td>
                        <td><strong>Excellent conductor</strong> of electricity. Only 3 valence electrons form bonds; the 4th electron is free (delocalized) to move between layers.</td>
                        <td>Dark solid at room temperature; semiconductor under specific dopant conditions.</td>
                    </tr>
                    <tr>
                        <td><strong>Hardness &amp; Texture</strong></td>
                        <td><strong>Hardest natural substance known</strong>. Rigid 3D directional bonding resists any deformation.</td>
                        <td><strong>Soft, smooth, and slippery</strong>. Layers are held by weak van der Waals forces and slide over one another easily.</td>
                        <td>Relatively soft molecular solid compared to diamond.</td>
                    </tr>
                    <tr>
                        <td><strong>Primary Uses</strong></td>
                        <td>Glass cutting tools, rock drilling bits, jewelry (due to high refractive index &amp; total internal reflection).</td>
                        <td>Electrode in dry cells, lubricant in high-temperature machinery (where oil vaporizes), pencil lead.</td>
                        <td>Nanotechnology, catalysts, drug delivery systems, material science.</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <div class="yellow-box"><span class="box-label">Deep-Cut Board Fact</span>
            <h3>Synthetic Diamonds</h3>
            <p>Pure carbon can be transformed into synthetic diamond by subjecting it to <strong>extremely high pressure ($50,000 - 100,000\\text{ atm}$) and temperature ($2000 - 3000^\circ\\text{C}$)</strong>. These synthetic diamonds are small in size but physically and chemically identical to natural diamonds.</p>
        </div>

        <!-- ========================================== -->
        <!-- SECTION 5: VERSATILE NATURE OF CARBON      -->
        <!-- ========================================== -->
        <h2>5. The Versatile Nature of Carbon (Why Millions of Compounds?)</h2>
        <p>Currently, chemists have identified over <strong>3 million</strong> organic carbon compounds, outnumbering all compounds formed by all the other 117 elements combined! Two unique foundational properties of carbon explain this extraordinary diversity:</p>

        <div class="blue-box"><span class="box-label">Factor 1</span>
            <h3>1. Catenation</h3>
            <p><strong>Definition:</strong> The unique ability of carbon atoms to link with one another through covalent bonds to form long, stable chains and rings is called <strong>Catenation</strong>.</p>
            <ul>
                <li><strong>Chain Varieties:</strong> Straight continuous chains, branched chains, or closed cyclic rings.</li>
                <li><strong>Bond Multiplicity:</strong> Carbon atoms can link via single bonds ($C - C$), double bonds ($C = C$), or triple bonds ($C \\equiv C$).</li>
                <li><strong>Why only Carbon exhibits such massive catenation?</strong> The $C - C$ single bond energy is extremely high ($347\\text{ kJ/mol}$), making carbon chains exceptionally strong and durable. While Silicon also shows catenation with hydrogen, it forms chains of at most 7 to 8 atoms which are thermally unstable and violently reactive.</li>
            </ul>
        </div>

        <div class="green-box"><span class="box-label">Factor 2</span>
            <h3>2. Tetravalency</h3>
            <p>Carbon has 4 valence electrons. It can form 4 covalent bonds with atoms of other carbon atoms, or monovalent atoms ($H, Cl, Br$), divalent atoms ($O, S$), and trivalent atoms ($N$). This yields diverse families of compounds with specialized chemical properties.</p>
        </div>

        <div class="pink-box"><span class="box-label">Factor 3</span>
            <h3>3. Small Atomic Size (Strong Bond Stability)</h3>
            <p>Carbon has an extremely small atomic radius ($77\\text{ pm}$). The nucleus with its $+6$ positive charge is situated very close to the shared electron pairs, holding them with immense electrostatic attraction. Hence, carbon-carbon and carbon-heteroatom bonds are unusually strong and chemically stable.</p>
        </div>

        <div class="yellow-box"><span class="box-label">Historical Milestone</span>
            <h3>The Disproval of the "Vital Force Theory"</h3>
            <p>Earlier scientists believed that organic compounds could only be synthesized inside living organisms under the influence of a mysterious <strong>"Vital Force"</strong>. In <strong>1828, German chemist Friedrich W&ouml;hler</strong> disproved this theory by heating an inorganic salt, <strong>Ammonium Cyanate ($NH_4CNO$)</strong>, in the laboratory and successfully synthesizing <strong>Urea ($NH_2CONH_2$)</strong>, an organic compound found in animal urine:</p>
            <div class="formula-badge">NH<sub>4</sub>CNO (Ammonium cyanate - Inorganic) &xrightarrow{\\Delta} NH<sub>2</sub>CONH<sub>2</sub> (Urea - Organic)</div>
        </div>
    '''
    return (html
        .replace('__SVG_H2__', make_svgs.get_svg_h2())
        .replace('__SVG_CL2__', make_svgs.get_svg_cl2())
        .replace('__SVG_O2__', make_svgs.get_svg_o2())
        .replace('__SVG_N2__', make_svgs.get_svg_n2())
        .replace('__SVG_H2O__', make_svgs.get_svg_h2o())
        .replace('__SVG_NH3__', make_svgs.get_svg_nh3())
        .replace('__SVG_CH4__', make_svgs.get_svg_ch4())
        .replace('__SVG_CO2__', make_svgs.get_svg_co2())
        .replace('__SVG_S8__', make_svgs.get_svg_s8())
        .replace('__SVG_ALLOTROPES__', make_svgs.get_svg_allotropes())
    )
