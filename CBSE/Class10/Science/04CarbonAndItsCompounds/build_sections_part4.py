"""
build_sections_part4.py - Sections 13, 14, 15 and Footer
"""
import make_svgs

def get_sections_13_to_end():
    html = r'''
        <!-- ========================================== -->
        <!-- SECTION 13: SOAPS AND DETERGENTS           -->
        <!-- ========================================== -->
        <h2>13. Soaps and Detergents: The Chemistry of Cleansing</h2>
        <p>Most common dirt on clothes and skin is oily or greasy in nature. Water, being a polar solvent, cannot wet or dissolve non-polar oil molecules alone. Cleansing agents bridge this chemical gap:</p>

        <h3>A. What is a Soap?</h3>
        <p>A soap is the <strong>Sodium or Potassium salt of a long-chain carboxylic acid (fatty acid)</strong> containing 15 to 18 carbon atoms (e.g., Sodium Stearate: $C_{17}H_{35}COO^-Na^+$, Sodium Palmitate: $C_{15}H_{31}COO^-Na^+$, Sodium Oleate: $C_{17}H_{33}COO^-Na^+$).</p>

        __SVG_SOAP_MOLECULE__

        <p>A soap molecule has two chemically distinct ends with opposing properties:</p>
        <ol>
            <li><strong>The Hydrophobic Tail (Water-Hating):</strong> A long non-polar hydrocarbon chain (e.g., $-C_{17}H_{35}$). It is insoluble in water but soluble in oils, fats, and grease.</li>
            <li><strong>The Hydrophilic Head (Water-Loving):</strong> A short, polar ionic head ($-COO^-Na^+$ or $-COO^-K^+$). It interacts strongly with polar water molecules and is soluble in water.</li>
        </ol>

        <h3>B. Mechanism of Cleansing Action: The Soap Micelle</h3>
        <p>When soap is dissolved in water, the molecules assemble into spherical aggregates called <strong>Micelles</strong>:</p>
        <ul>
            <li><strong>Radial Orientation:</strong> The hydrophobic hydrocarbon tails cluster together in the <strong>interior</strong> of the sphere to escape contact with water. The hydrophilic ionic heads point outward at the <strong>surface</strong>, interacting with surrounding water molecules.</li>
            <li><strong>Trapping the Dirt:</strong> When dirty, oily fabric is soaked in this soap solution, the hydrophobic tails embed themselves directly into the oily dirt droplet, while the ionic heads remain anchored in water.</li>
            <li><strong>Emulsification &amp; Lifting:</strong> The soap micelle completely encapsulates the oily dirt droplet at its hydrophobic core, forming a stable <strong>oil-in-water emulsion</strong>.</li>
            <li><strong>Colloidal Dispersion:</strong> Because all micelles have negatively charged outer surfaces ($-COO^-$), strong <strong>electrostatic ion-ion repulsions</strong> prevent the micelles from coagulating or precipitating. They remain stably suspended in water.</li>
            <li><strong>Optical Appearance (Cloudiness):</strong> Soap micelles are colloidal aggregates large enough to <strong>scatter incident light (Tyndall Effect)</strong>, making soap solutions appear cloudy or translucent.</li>
            <li><strong>Role of Mechanical Agitation:</strong> Beating clothes on a stone, scrubbing with a brush, or spinning in a washing machine provides the shear force needed to pull the dirt-loaded micelles completely off the fabric fibers so they can be rinsed away with water!</li>
        </ul>

        __SVG_MICELLE__

        <div class="image-placeholder">
            <div class="placeholder-icon">&#128247;</div>
            <div class="placeholder-title">[Image Placeholder: Activity 4.10 Oil & Water Emulsion Test]</div>
            <div class="placeholder-desc">Two test tubes (A: Water + Oil alone showing separate layers; B: Water + Oil + Soap showing uniform cloudy emulsion).</div>
        </div>

        <h3>C. Hard Water vs Soft Water: The Problem of Scum</h3>
        <p><strong>Hard water</strong> contains dissolved salts of Calcium and Magnesium (such as $Ca(HCO_3)_2, Mg(HCO_3)_2, CaCl_2, MgSO_4$).</p>
        <p>When soap is added to hard water, the sodium ions in soap are displaced by Calcium and Magnesium ions, precipitating out an insoluble, curdy white solid called <strong>Scum</strong>:</p>
        
        <div class="formula-badge">2C<sub>17</sub>H<sub>35</sub>COONa (Soluble Soap) + Ca<sup>2+</sup> &rarr; (C<sub>17</sub>H<sub>35</sub>COO)<sub>2</sub>Ca&darr; (Insoluble Calcium Stearate / Scum) + 2Na<sup>+</sup></div>
        
        <p><strong>Consequences of Scum:</strong></p>
        <ul>
            <li>Large quantities of soap are wasted just neutralizing the $Ca^{2+}$ and $Mg^{2+}$ ions before lather can form.</li>
            <li>The sticky scum adheres to fabric fibers, making clothes stiff, dull, and discolored.</li>
        </ul>

        <h3>D. Synthetic Detergents</h3>
        <p><strong>Definition:</strong> Detergents are generally <strong>sodium salts of long-chain alkyl benzene sulphonic acids</strong> (e.g., $R - C_6H_4 - SO_3^-Na^+$) or <strong>ammonium salts with chloride or bromide ions</strong>.</p>

        <div class="vardaan-table-container">
            <table class="vardaan-table">
                <thead>
                    <tr>
                        <th style="width: 25%;">Property</th>
                        <th style="width: 38%;">Soap</th>
                        <th style="width: 37%;">Synthetic Detergent</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><strong>Chemical Nature</strong></td>
                        <td>Sodium or Potassium salts of long-chain fatty acids ($-COO^-Na^+$).</td>
                        <td>Sodium salts of sulphonic acids ($-SO_3^-Na^+$) or ammonium salts.</td>
                    </tr>
                    <tr>
                        <td><strong>Performance in Hard Water</strong></td>
                        <td><strong>Ineffective</strong>. Forms insoluble curdy white precipitate (Scum).</td>
                        <td><strong>Highly effective</strong>. The charged sulphonate heads do not form insoluble precipitates with $Ca^{2+}$ or $Mg^{2+}$.</td>
                    </tr>
                    <tr>
                        <td><strong>Action in Acidic Medium</strong></td>
                        <td>Cannot be used in acidic water (precipitates as free fatty acids).</td>
                        <td>Remains effective even in mildly acidic water.</td>
                    </tr>
                    <tr>
                        <td><strong>Biodegradability</strong></td>
                        <td><strong>100% Biodegradable</strong>; causes no water pollution.</td>
                        <td>Some branched-chain detergents are non-biodegradable and create persistent foam in rivers and sewage systems.</td>
                    </tr>
                    <tr>
                        <td><strong>Cleansing Power</strong></td>
                        <td>Mild cleansing action.</td>
                        <td>Strong cleansing action; used in laundry powders, dishwashing bars, and shampoos.</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- ========================================== -->
        <!-- SECTION 14: SENIOR TEACHER'S DESK          -->
        <!-- ========================================== -->
        <div class="exam-insight">
            <div class="insight-tag">Senior Teacher's Desk &bull; CBSE 100/100 Blueprint</div>
            <div class="insight-container">
                <div class="insight-card">
                    <p class="insight-card-title">Trap 1: Counting Covalent Bonds in Ethane ($C_2H_6$)</p>
                    <p class="insight-card-content">Students often answer <strong>6</strong> because they only count the 6 $C-H$ bonds and forget the central $C-C$ bond! Ethane has <strong>7 covalent bonds</strong>. For propane ($C_3H_8$), it is <strong>10 covalent bonds</strong>.</p>
                </div>
                <div class="insight-card pink">
                    <p class="insight-card-title">Trap 2: Structural Isomerism Eligibility</p>
                    <p class="insight-card-content">Remember that Methane ($C_1$), Ethane ($C_2$), and Propane ($C_3$) do NOT exhibit structural isomerism. The minimum number of carbon atoms required to show structural isomerism in alkanes is <strong>4 (Butane)</strong>.</p>
                </div>
                <div class="insight-card yellow">
                    <p class="insight-card-title">Trap 3: Minimum Carbons for a Ketone</p>
                    <p class="insight-card-content">A ketone group ($>C=O$) must be bonded to two carbon atoms on either side (it cannot be terminal; a terminal carbonyl is an aldehyde!). Therefore, the smallest possible ketone is <strong>Propanone ($CH_3COCH_3$)</strong> with <strong>3 carbon atoms</strong>.</p>
                </div>
                <div class="insight-card">
                    <p class="insight-card-title">Sure-Shot Distinction: Alcohol vs Carboxylic Acid</p>
                    <p class="insight-card-content">If asked to distinguish between Ethanol and Ethanoic acid in the exam, ALWAYS write the <strong>Sodium Hydrogen Carbonate ($NaHCO_3$) test</strong>:
                    <br>&bull; Ethanoic acid gives <strong>brisk effervescence</strong> of $CO_2$ gas which turns lime water milky.
                    <br>&bull; Ethanol shows <strong>no reaction</strong> with $NaHCO_3$.</p>
                </div>
                <div class="insight-card pink">
                    <p class="insight-card-title">Conceptual Logic: Will Micelle Form in Ethanol?</p>
                    <p class="insight-card-content"><strong>NO!</strong> Micelle formation occurs because water is polar and repels the hydrophobic hydrocarbon tail. Ethanol is an organic solvent; the hydrocarbon tail easily dissolves in ethanol, so there is no driving force for the tails to aggregate inwards. Hence, <strong>soap does NOT form micelles in ethanol</strong>.</p>
                </div>
            </div>
        </div>

        <!-- ========================================== -->
        <!-- SECTION 15: VARDAAN PRACTICE ZONE (PYQS)   -->
        <!-- ========================================== -->
        <h2>15. Vardaan Practice Zone: Board Exam PYQs &amp; HOTS Challenge</h2>
        <p style="color: var(--meta-text);">Carefully curated questions covering the entire 10-year spectrum of CBSE Board Examinations with standard scoring points.</p>

        <!-- Q1 -->
        <div class="question-box"><span class="box-label">CBSE 2024 (1 Mark)</span>
            <strong>Q1. A hydrocarbon with formula $C_4H_8$ belongs to which homologous series? Write its structural formula and IUPAC name.</strong>
            <p><strong>Ans:</strong> The general formula is $C_n H_{2n}$ (with $n = 4$). Thus, it belongs to the <strong>Alkene homologous series</strong>.<br>
            Structural formula: $CH_3 - CH_2 - CH = CH_2$ (or $CH_3 - CH = CH - CH_3$).<br>
            IUPAC Name: <strong>But-1-ene</strong> (or <strong>But-2-ene</strong>).</p>
        </div>

        <!-- Q2 -->
        <div class="question-box"><span class="box-label">CBSE 2023 (2 Marks)</span>
            <strong>Q2. Why is the conversion of ethanol to ethanoic acid considered an oxidation reaction? Name the reagents used.</strong>
            <p><strong>Ans:</strong> 
            <br>1. In this reaction, one molecule of Ethanol ($CH_3CH_2OH$) gains one oxygen atom and loses two hydrogen atoms to become Ethanoic acid ($CH_3COOH$). Since oxidation is defined as the addition of oxygen and/or removal of hydrogen, this is an oxidation reaction:
            <br>$$\text{CH}_3\text{CH}_2\text{OH} + 2[\text{O}] \xrightarrow{\text{Oxidizing Agent}} \text{CH}_3\text{COOH} + \text{H}_2\text{O}$$
            2. <strong>Reagents:</strong> Alkaline Potassium Permanganate ($\text{alk. } KMnO_4 + \Delta$) OR Acidified Potassium Dichromate ($\text{acid. } K_2Cr_2O_7 + \Delta$).</p>
        </div>

        <!-- Q3 -->
        <div class="question-box"><span class="box-label">CBSE 2023 (3 Marks)</span>
            <strong>Q3. An organic compound 'A' having molecular formula $C_2H_4O_2$ turns blue litmus red and reacts with sodium hydrogen carbonate to produce brisk effervescence of gas 'B'. When 'A' is heated with ethanol in the presence of conc. $H_2SO_4$, a sweet-smelling compound 'C' is formed.
            <br>(a) Identify A, B, and C.
            <br>(b) Write the balanced chemical equations for both reactions.
            <br>(c) State the role of conc. $H_2SO_4$ in the second reaction.</strong>
            <p><strong>Ans:</strong>
            <br>(a) <strong>Identifications:</strong>
            <br>&bull; <strong>A</strong> is <strong>Ethanoic acid (Acetic acid)</strong>: $CH_3COOH$
            <br>&bull; <strong>B</strong> is <strong>Carbon dioxide gas</strong>: $CO_2$
            <br>&bull; <strong>C</strong> is <strong>Ethyl ethanoate (an ester)</strong>: $CH_3COOC_2H_5$
            <br>(b) <strong>Equations:</strong>
            <br>&bull; $\text{CH}_3\text{COOH} + \text{NaHCO}_3 \rightarrow \text{CH}_3\text{COONa} + \text{H}_2\text{O} + \text{CO}_2\uparrow$
            <br>&bull; $\text{CH}_3\text{COOH} + \text{C}_2\text{H}_5\text{OH} \xrightarrow{\text{conc. } H_2SO_4} \text{CH}_3\text{COOC}_2\text{H}_5 + \text{H}_2\text{O}$
            <br>(c) <strong>Role of conc. $H_2SO_4$:</strong> It acts as an <strong>acid catalyst</strong> to accelerate the rate of reaction, and as a <strong>dehydrating agent</strong> that absorbs the water produced, driving the equilibrium forward.</p>
        </div>

        <!-- Q4 -->
        <div class="question-box"><span class="box-label">CBSE 2022 (2 Marks)</span>
            <strong>Q4. What is hydrogenation? What is its industrial application? Name the catalyst used.</strong>
            <p><strong>Ans:</strong>
            <br>&bull; <strong>Definition:</strong> The addition of hydrogen gas across the double/triple bonds of an unsaturated organic compound to yield a saturated compound is called <strong>Hydrogenation</strong>.
            <br>&bull; <strong>Industrial Application:</strong> Used in the manufacture of solid vegetable ghee (Vanaspati) from liquid vegetable oils.
            <br>&bull; <strong>Catalyst:</strong> Finely divided <strong>Nickel ($Ni$)</strong> or <strong>Palladium ($Pd$)</strong> at $\approx 473\text{ K}$.</p>
        </div>

        <!-- Q5 -->
        <div class="question-box"><span class="box-label">CBSE 2020 (3 Marks)</span>
            <strong>Q5. Write the molecular formula of the following compounds and draw their electron dot structures:
            <br>(a) Ethanoic acid &nbsp;&nbsp;&nbsp; (b) Propanone &nbsp;&nbsp;&nbsp; (c) Hydrogen Sulphide ($H_2S$)</strong>
            <p><strong>Ans:</strong>
            <br><strong>(a) Ethanoic Acid:</strong> Formula is $CH_3COOH$. Central carbon forms 3 bonds with H and 1 with second carbon. The second carbon forms a double bond ($=O$) with one oxygen and a single bond ($-OH$) with the hydroxyl oxygen.
            <br><strong>(b) Propanone:</strong> Formula is $CH_3COCH_3$. Two methyl carbons bond to the central carbonyl carbon ($C=O$), which has 4 shared electron pairs with oxygen.
            <br><strong>(c) Hydrogen Sulphide:</strong> Formula is $H_2S$. Central Sulphur atom ($2, 8, 6$) shares one electron with each of the two Hydrogen atoms, leaving <strong>two lone pairs</strong> on the Sulphur atom.</p>
        </div>

        <!-- Q6 -->
        <div class="question-box"><span class="box-label">CBSE 2019 (2 Marks)</span>
            <strong>Q6. Why are carbon and its compounds used as fuels for most applications? Give two reasons.</strong>
            <p><strong>Ans:</strong>
            <br>1. <strong>High Calorific Value:</strong> Carbon and hydrocarbons burn with a large release of thermal energy per unit mass due to strong $C-O$ and $H-O$ bond formation.
            <br>2. <strong>Optimum Ignition Temperature &amp; Controllable Combustion:</strong> They ignite easily at moderate temperatures without exploding and burn steadily.
            <br>3. <strong>Availability:</strong> Abundantly available as coal, petroleum, natural gas, and biomass.</p>
        </div>

        <!-- Q7 -->
        <div class="question-box"><span class="box-label">CBSE 2018 (3 Marks)</span>
            <strong>Q7. Explain the formation of scum when hard water is treated with soap. Why do detergents solve this problem?</strong>
            <p><strong>Ans:</strong>
            <br>1. Hard water contains dissolved calcium ($Ca^{2+}$) and magnesium ($Mg^{2+}$) ions. When soap is added, the sodium ions in soap molecules are replaced by calcium/magnesium ions, forming an insoluble, curdy white precipitate called <strong>scum</strong>:
            <br>$$2C_{17}H_{35}COONa + Ca^{2+} \rightarrow (C_{17}H_{35}COO)_2Ca\downarrow + 2Na^+$$
            2. <strong>Why detergents solve this:</strong> Detergents are sodium salts of sulphonic acids ($-SO_3^-Na^+$). Their charged sulphonate groups do not form insoluble precipitates with $Ca^{2+}$ and $Mg^{2+}$ ions. Hence, detergents form rich lather even in hard water without producing scum.</p>
        </div>

        <!-- Q8 -->
        <div class="question-box"><span class="box-label">CBSE 2018 (2 Marks)</span>
            <strong>Q8. What happens when ethanol is heated with excess concentrated sulphuric acid at 443 K? Write the balanced chemical equation and mention the role of $H_2SO_4$.</strong>
            <p><strong>Ans:</strong> Ethanol undergoes <strong>dehydration</strong> to form <strong>Ethene</strong> gas:
            <br>$$\text{CH}_3\text{CH}_2\text{OH} \xrightarrow{\text{Conc. } H_2SO_4, 443\text{ K}} \text{CH}_2=\text{CH}_2 + \text{H}_2\text{O}$$
            <strong>Role of Concentrated $H_2SO_4$:</strong> It acts as a <strong>dehydrating agent</strong>, removing the elements of water from ethanol.</p>
        </div>

        <!-- Q9 -->
        <div class="question-box"><span class="box-label">HOTS &bull; CBSE Exemplar (3 Marks)</span>
            <strong>Q9. A mixture of oxygen and ethyne is burnt for welding. Why is a mixture of ethyne and air not used?</strong>
            <p><strong>Ans:</strong> Ethyne ($C_2H_2$) is an unsaturated hydrocarbon containing a high percentage of carbon ($92.3\%$). When ethyne is burnt in air, the oxygen supply is insufficient, leading to <strong>incomplete combustion</strong>. This produces a yellow, highly sooty flame with low temperature, inadequate for melting and welding metals.
            <br>When burnt in pure <strong>oxygen ($O_2$)</strong>, ethyne undergoes complete combustion, producing an extremely hot, clean, non-luminous flame called the <strong>Oxy-acetylene flame</strong>, reaching temperatures of around <strong>$3000^\circ\text{C}$</strong>, which easily welds metals.</p>
        </div>

        <!-- Q10 -->
        <div class="question-box"><span class="box-label">CBSE 2020 (2 Marks)</span>
            <strong>Q10. Why is pure ethanoic acid known as 'glacial acetic acid'? What is vinegar?</strong>
            <p><strong>Ans:</strong>
            <br>&bull; <strong>Glacial Acetic Acid:</strong> The melting point of pure ethanoic acid is <strong>$290\text{ K} (17^\circ\text{C})$</strong>. During cold winters, it easily freezes into transparent, ice-like crystals, resembling a glacier. Hence, it is called glacial acetic acid.
            <br>&bull; <strong>Vinegar:</strong> A dilute <strong>$5\% \text{ to } 8\%$ solution of acetic acid in water</strong> is commercially called Vinegar.</p>
        </div>

        <!-- Q11 -->
        <div class="question-box"><span class="box-label">CBSE 2017 (2 Marks)</span>
            <strong>Q11. What is denatured alcohol? Why is it prepared?</strong>
            <p><strong>Ans:</strong>
            <br>&bull; <strong>Denatured alcohol</strong> is commercial ethanol made completely unfit for human consumption by adding toxic additives like <strong>Methanol (5%), Pyridine</strong>, and a blue dye (such as copper sulphate).
            <br>&bull; <strong>Purpose:</strong> Ethanol is supplied duty-free for industrial manufacturing and as a solvent. To prevent its illegal diversion and misuse as an alcoholic beverage, it is denatured.</p>
        </div>

        <!-- Q12 -->
        <div class="question-box"><span class="box-label">CBSE 2019 (3 Marks)</span>
            <strong>Q12. What are the two vital properties of carbon that lead to the formation of a huge number of carbon compounds? Explain briefly.</strong>
            <p><strong>Ans:</strong>
            <br>1. <strong>Catenation:</strong> Carbon's unique ability to form strong covalent bonds with other carbon atoms, leading to straight chains, branched chains, and rings of varying lengths.
            <br>2. <strong>Tetravalency:</strong> Having 4 valence electrons, carbon can bond with 4 other atoms (monovalent, divalent, or trivalent), producing a diverse array of functional compounds.</p>
        </div>

        <!-- Q13 -->
        <div class="question-box"><span class="box-label">HOTS Challenge (3 Marks)</span>
            <strong>Q13. Which of the following hydrocarbons undergo addition reactions:
            <br>$C_2H_6, C_3H_8, C_3H_6, C_2H_2, CH_4$
            <br>Give a reason for your selection and write the reaction for one of them.</strong>
            <p><strong>Ans:</strong>
            <br>&bull; Only <strong>unsaturated hydrocarbons</strong> (alkenes and alkynes) undergo addition reactions.
            <br>&bull; Among the given compounds, <strong>$C_3H_6$ (Propene)</strong> and <strong>$C_2H_2$ (Ethyne)</strong> undergo addition reactions.
            <br>&bull; $C_2H_6, C_3H_8,$ and $CH_4$ are saturated alkanes ($C_n H_{2n+2}$) and undergo substitution reactions instead.
            <br>&bull; <strong>Reaction:</strong>
            <br>$$\text{CH}_3-\text{CH}=\text{CH}_2 + \text{H}_2 \xrightarrow{Ni, \Delta} \text{CH}_3-\text{CH}_2-\text{CH}_3 \text{ (Propane)}$$</p>
        </div>

        <!-- Q14 -->
        <div class="question-box"><span class="box-label">CBSE 2024 (2 Marks)</span>
            <strong>Q14. What change will you observe if you test a soap solution with:
            <br>(a) Blue Litmus paper &nbsp;&nbsp;&nbsp; (b) Red Litmus paper? Explain your answer.</strong>
            <p><strong>Ans:</strong>
            <br>(a) <strong>Blue Litmus:</strong> No change (remains blue).
            <br>(b) <strong>Red Litmus:</strong> Turns <strong>Blue</strong>.
            <br><strong>Explanation:</strong> Soap is the salt of a <strong>weak fatty acid</strong> (e.g., stearic acid) and a <strong>strong base</strong> ($NaOH$). In aqueous solution, it hydrolyzes to produce excess Hydroxide ions ($OH^-$), making the soap solution <strong>basic in nature</strong> ($pH > 7$).</p>
        </div>

        <!-- Q15 -->
        <div class="question-box"><span class="box-label">HOTS &bull; CBSE 2020 (3 Marks)</span>
            <strong>Q15. Write the names and structures of the three structural isomers of pentane ($C_5H_{12}$).</strong>
            <p><strong>Ans:</strong>
            <br>1. <strong>n-Pentane:</strong> $CH_3 - CH_2 - CH_2 - CH_2 - CH_3$
            <br>2. <strong>Isopentane (2-Methylbutane):</strong>
            <br>$$CH_3 - CH(CH_3) - CH_2 - CH_3$$
            3. <strong>Neopentane (2,2-Dimethylpropane):</strong>
            <br>$$C(CH_3)_4$$</p>
        </div>

        <!-- Q16 -->
        <div class="question-box"><span class="box-label">CBSE 2021 (2 Marks)</span>
            <strong>Q16. While cooking, if the bottom of the cooking vessel gets blackened on the outside, what does it signify? How can it be corrected?</strong>
            <p><strong>Ans:</strong>
            <br>&bull; <strong>Significance:</strong> It means that the fuel is undergoing <strong>incomplete combustion</strong> due to an insufficient supply of air (oxygen). This produces unburnt carbon particles (soot) that deposit on the vessel, wasting fuel.
            <br>&bull; <strong>Correction:</strong> Clean the air inlets/holes of the burner so that sufficient air enters to ensure complete combustion with a clean blue flame.</p>
        </div>

        <!-- Q17 -->
        <div class="question-box"><span class="box-label">HOTS Challenge (3 Marks)</span>
            <strong>Q17. Explain why Diamond has a very high melting point, whereas Methane has a very low melting point, even though both are covalent compounds of carbon.</strong>
            <p><strong>Ans:</strong>
            <br>&bull; <strong>Diamond:</strong> Consists of a giant 3-dimensional network of carbon atoms where every atom is covalently linked to 4 others by strong covalent bonds. Melting diamond requires breaking a vast number of these extremely strong covalent bonds throughout the entire crystal, requiring tremendous thermal energy ($> 3500^\circ\text{C}$).
            <br>&bull; <strong>Methane ($CH_4$):</strong> Composed of simple discrete covalent molecules. The internal $C-H$ bonds are strong, but the <strong>intermolecular forces</strong> holding separate methane molecules together are weak van der Waals forces. These weak intermolecular attractions are easily overcome at very low temperatures ($m.p. = 90\text{ K} = -183^\circ\text{C}$).</p>
        </div>

        <!-- Q18 -->
        <div class="question-box"><span class="box-label">CBSE 2022 (2 Marks)</span>
            <strong>Q18. Give a chemical test to distinguish between:
            <br>(a) Ethane and Ethene
            <br>(b) Ethanol and Ethanoic Acid</strong>
            <p><strong>Ans:</strong>
            <br>(a) <strong>Ethane vs Ethene:</strong> Pass the gases through <strong>Bromine water</strong> (reddish-brown). Ethene rapidly decolorizes the bromine water, while Ethane causes no color change.
            <br>(b) <strong>Ethanol vs Ethanoic Acid:</strong> Add a pinch of <strong>Sodium Bicarbonate ($NaHCO_3$)</strong>. Ethanoic acid produces brisk effervescence of $CO_2$ gas which turns lime water milky. Ethanol does not react.</p>
        </div>

        <!-- BRANDING FOOTER -->
        <div class="branding-footer">
            <p class="created-by">Created by Team Vardaan &hearts;</p>
            <p class="powered-by">Powered by Vardaan Comet</p>
        </div>

    </div>

    <!-- THEME TOGGLE LOGIC -->
    <script>
        function toggleTheme() {
            document.documentElement.classList.toggle('dark-mode');
        }
    </script>

</body>
</html>
    '''
    return (html
        .replace('__SVG_SOAP_MOLECULE__', make_svgs.get_svg_soap_molecule())
        .replace('__SVG_MICELLE__', make_svgs.get_svg_micelle())
    )
