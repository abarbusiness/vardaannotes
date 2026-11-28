"""
build_sections_part2.py - Sections 6 to 10 of Chapter 4
"""
import make_svgs

def get_sections_6_to_10():
    html = r'''
        <!-- ========================================== -->
        <!-- SECTION 6: SATURATED & UNSATURATED         -->
        <!-- ========================================== -->
        <h2>6. Saturated and Unsaturated Carbon Compounds (Hydrocarbons)</h2>
        <p>Compounds containing <strong>only Carbon and Hydrogen</strong> atoms are known as <strong>Hydrocarbons</strong>. They are categorized based on the nature of carbon-carbon bonds:</p>

        <div class="vardaan-table-container">
            <table class="vardaan-table">
                <thead>
                    <tr>
                        <th style="width: 20%;">Class</th>
                        <th style="width: 25%;">Bond Type</th>
                        <th style="width: 20%;">General Formula</th>
                        <th style="width: 35%;">Chemical Reactivity</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><strong>Alkanes</strong> (Saturated)</td>
                        <td>Only single $C - C$ bonds</td>
                        <td><strong>$C_n H_{2n+2}$</strong></td>
                        <td>Fairly unreactive (paraffins); undergo <strong>substitution reactions</strong> in sunlight; burn with a clean blue flame.</td>
                    </tr>
                    <tr>
                        <td><strong>Alkenes</strong> (Unsaturated)</td>
                        <td>Contains at least one $C = C$ double bond</td>
                        <td><strong>$C_n H_{2n}$</strong> ($n \\ge 2$)</td>
                        <td>Highly reactive; undergo <strong>addition reactions</strong> with $H_2, Br_2$; burn with a yellow sooty flame.</td>
                    </tr>
                    <tr>
                        <td><strong>Alkynes</strong> (Unsaturated)</td>
                        <td>Contains at least one $C \\equiv C$ triple bond</td>
                        <td><strong>$C_n H_{2n-2}$</strong> ($n \\ge 2$)</td>
                        <td>Very reactive; undergo <strong>addition reactions</strong> readily; burn with smoky flame due to high carbon content.</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <h3>A. Ethane ($C_2H_6$) - Saturated Hydrocarbon</h3>
        <p>In Ethane, two carbon atoms are linked by a single covalent bond, and the remaining 3 valencies of each carbon are satisfied by hydrogen atoms.</p>
        __SVG_ETHANE__

        <h3>B. Ethene ($C_2H_4$) - Unsaturated Hydrocarbon with Double Bond</h3>
        <p>If each carbon bonds with only two hydrogens, each carbon has one unsatisfied valency. This demands a <strong>double bond ($C = C$)</strong> between the two carbon atoms.</p>
        __SVG_ETHENE__

        <h3>C. Ethyne ($C_2H_2$) - Unsaturated Hydrocarbon with Triple Bond</h3>
        <p>In ethyne (commonly known as acetylene), each carbon is attached to only one hydrogen atom. To satisfy their tetravalency, the two carbon atoms share three pairs of electrons, establishing a <strong>triple bond ($C \\equiv C$)</strong>.</p>
        __SVG_ETHYNE__

        <!-- ========================================== -->
        <!-- SECTION 7: CHAINS, BRANCHES & ISOMERISM    -->
        <!-- ========================================== -->
        <h2>7. Chains, Branches, Rings &amp; Structural Isomerism</h2>
        <p>Depending on how carbon atoms assemble, hydrocarbons can form linear straight chains, branched structures, or closed cyclic rings.</p>

        <div class="vardaan-table-container">
            <table class="vardaan-table">
                <thead>
                    <tr>
                        <th>No. of C</th>
                        <th>Name</th>
                        <th>Molecular Formula</th>
                        <th>Condensed Formula</th>
                        <th>No. of Covalent Bonds</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><td>1</td><td><strong>Methane</strong></td><td>$CH_4$</td><td>$CH_4$</td><td>4 bonds</td></tr>
                    <tr><td>2</td><td><strong>Ethane</strong></td><td>$C_2H_6$</td><td>$CH_3 - CH_3$</td><td>7 bonds</td></tr>
                    <tr><td>3</td><td><strong>Propane</strong></td><td>$C_3H_8$</td><td>$CH_3 - CH_2 - CH_3$</td><td>10 bonds</td></tr>
                    <tr><td>4</td><td><strong>Butane</strong></td><td>$C_4H_{10}$</td><td>$CH_3 - (CH_2)_2 - CH_3$</td><td>13 bonds</td></tr>
                    <tr><td>5</td><td><strong>Pentane</strong></td><td>$C_5H_{12}$</td><td>$CH_3 - (CH_2)_3 - CH_3$</td><td>16 bonds</td></tr>
                    <tr><td>6</td><td><strong>Hexane</strong></td><td>$C_6H_{14}$</td><td>$CH_3 - (CH_2)_4 - CH_3$</td><td>19 bonds</td></tr>
                </tbody>
            </table>
        </div>

        <div class="blue-box"><span class="box-label">Master Formula for Counting Bonds</span>
            <p>For any acyclic alkane with formula $C_n H_{2n+2}$, the total number of covalent bonds is given by:</p>
            <div class="formula-badge">Total Covalent Bonds in Alkane = 3n + 1 (where n is the number of Carbon atoms)</div>
            <p><em>Example:</em> For Ethane ($C_2H_6$), $n = 2 \\implies 3(2) + 1 = 7\\text{ bonds}$ (1 $C-C$ bond + 6 $C-H$ bonds). This is a favorite 1-mark CBSE question!</p>
        </div>

        <h3>A. Structural Isomerism</h3>
        <p><strong>Definition:</strong> Compounds that possess the <strong>same molecular formula</strong> but have <strong>different structural arrangements</strong> of atoms in the molecule are called <strong>Structural Isomers</strong>, and the phenomenon is called <strong>Structural Isomerism</strong>.</p>
        <p><em>Note:</em> The first three alkanes (Methane, Ethane, Propane) have only one possible structural arrangement. Hence, <strong>structural isomerism begins only from Butane ($C_4H_{10}$) onwards!</strong></p>

        __SVG_ISOMERS_BUTANE__
        __SVG_ISOMERS_PENTANE__

        <div class="green-box"><span class="box-label">Exam Classic</span>
            <p><strong>How many structural isomers are possible for Pentane ($C_5H_{12}$)?</strong><br>
            Pentane has <strong>three structural isomers</strong>:
            <br>1. <strong>n-Pentane:</strong> Straight chain ($CH_3-CH_2-CH_2-CH_2-CH_3$)
            <br>2. <strong>Isopentane (2-Methylbutane):</strong> 4-carbon chain with a methyl branch at C-2.
            <br>3. <strong>Neopentane (2,2-Dimethylpropane):</strong> 3-carbon chain with two methyl branches at C-2.
            </p>
        </div>

        <h3>B. Cyclic Hydrocarbons (Rings)</h3>
        <p>Carbon atoms can also connect in a ring to form cyclic compounds:</p>
        <ul>
            <li><strong>Saturated Cyclic Hydrocarbon (Cycloalkane):</strong> e.g., <strong>Cyclohexane ($C_6H_{12}$)</strong> or <strong>Cyclopentane ($C_5H_{10}$)</strong>. General formula: $C_n H_{2n}$ (same formula as alkenes, but having only single bonds!).</li>
            <li><strong>Unsaturated Cyclic Hydrocarbon (Aromatic):</strong> e.g., <strong>Benzene ($C_6H_6$)</strong>. Consists of a 6-carbon ring with alternating single and double bonds.</li>
        </ul>

        __SVG_CYCLIC__

        <!-- ========================================== -->
        <!-- SECTION 8: HETEROATOMS & FUNCTIONAL GROUPS -->
        <!-- ========================================== -->
        <h2>8. Heteroatoms and Functional Groups</h2>
        <p>In a hydrocarbon chain, one or more hydrogen atoms can be replaced by elements such as Oxygen, Nitrogen, Sulphur, or Halogens. The atom replacing hydrogen is termed a <strong>Heteroatom</strong>.</p>

        <div class="pink-box"><span class="box-label">Core Definition</span>
            <h3>What is a Functional Group?</h3>
            <p>An atom or a group of atoms containing a heteroatom that confers <strong>specific, characteristic chemical properties</strong> to the organic compound, regardless of the length or nature of the carbon chain, is called a <strong>Functional Group</strong>.</p>
        </div>

        __SVG_FUNCTIONAL_GROUPS__

        <div class="vardaan-table-container">
            <table class="vardaan-table">
                <thead>
                    <tr>
                        <th>Heteroatom</th>
                        <th>Class of Compound</th>
                        <th>Functional Group Formula</th>
                        <th>Prefix / Suffix</th>
                        <th>Representative Example</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>$Cl$ / $Br$ / $I$</td>
                        <td><strong>Haloalkane</strong></td>
                        <td>$-Cl$, $-Br$, $-I$</td>
                        <td>Prefix: Chloro-, Bromo-</td>
                        <td>Chloropropane ($CH_3CH_2CH_2Cl$)</td>
                    </tr>
                    <tr>
                        <td>Oxygen ($O$)</td>
                        <td><strong>Alcohol</strong></td>
                        <td>$-OH$</td>
                        <td>Suffix: <strong>&minus;ol</strong></td>
                        <td>Propanol ($CH_3CH_2CH_2OH$)</td>
                    </tr>
                    <tr>
                        <td>Oxygen ($O$)</td>
                        <td><strong>Aldehyde</strong></td>
                        <td>$-CHO$ (terminal $-C(=O)H$)</td>
                        <td>Suffix: <strong>&minus;al</strong></td>
                        <td>Propanal ($CH_3CH_2CHO$)</td>
                    </tr>
                    <tr>
                        <td>Oxygen ($O$)</td>
                        <td><strong>Ketone</strong></td>
                        <td>$>C=O$ (non-terminal carbonyl)</td>
                        <td>Suffix: <strong>&minus;one</strong></td>
                        <td>Propanone ($CH_3COCH_3$ - Acetone)</td>
                    </tr>
                    <tr>
                        <td>Oxygen ($O$)</td>
                        <td><strong>Carboxylic Acid</strong></td>
                        <td>$-COOH$ (carboxyl group)</td>
                        <td>Suffix: <strong>&minus;oic acid</strong></td>
                        <td>Propanoic acid ($CH_3CH_2COOH$)</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- ========================================== -->
        <!-- SECTION 9: HOMOLOGOUS SERIES               -->
        <!-- ========================================== -->
        <h2>9. The Homologous Series</h2>
        <p><strong>Definition:</strong> A series of organic compounds having the same functional group, sharing the same general molecular formula, and in which successive members differ from each other by a <strong>$-CH_2-$ unit</strong> (methylene group) is called a <strong>Homologous Series</strong>.</p>

        <div class="yellow-box"><span class="box-label">The 4 Golden Rules of Homologous Series</span>
            <ol>
                <li><strong>Common General Formula &amp; Functional Group:</strong> All members of a series can be represented by a single general formula (e.g., Alkanes: $C_n H_{2n+2}$; Alcohols: $C_n H_{2n+1}OH$).</li>
                <li><strong>Constant Structural Difference:</strong> Any two consecutive homologues differ by one carbon and two hydrogen atoms, i.e., a <strong>$-CH_2-$ group</strong>.</li>
                <li><strong>Constant Mass Difference:</strong> The molecular mass of any two consecutive members differs by exactly <strong>14 atomic mass units ($14\\text{ u}$)</strong> ($C = 12\\text{ u}, 2H = 2\\text{ u} \\implies 12 + 2 = 14\\text{ u}$).</li>
                <li><strong>Gradation in Physical Properties &amp; Identical Chemical Properties:</strong>
                    <ul>
                        <li><strong>Physical Properties:</strong> As molecular mass increases, the intermolecular van der Waals forces strengthen. Therefore, melting points, boiling points, and densities show a <strong>gradual increase</strong>, while solubility in water generally decreases.</li>
                        <li><strong>Chemical Properties:</strong> Because all members have the identical functional group, their <strong>chemical properties remain remarkably similar</strong>.</li>
                    </ul>
                </li>
            </ol>
        </div>

        <div class="activity-box"><span class="activity-label">Activity 4.2: Calculating Homologue Differences</span>
            <p>Let us analyze the Alcohol family ($C_n H_{2n+1}OH$):</p>
            <ul>
                <li><strong>Methanol ($CH_3OH$)</strong>: Mass $= 12 + 4(1) + 16 = 32\\text{ u}$</li>
                <li><strong>Ethanol ($C_2H_5OH$)</strong>: Mass $= 2(12) + 6(1) + 16 = 46\\text{ u}$ &rarr; Difference $= 46 - 32 = <strong>14\\text{ u}</strong> ($-CH_2-$)</li>
                <li><strong>Propanol ($C_3H_7OH$)</strong>: Mass $= 3(12) + 8(1) + 16 = 60\\text{ u}$ &rarr; Difference $= 60 - 46 = <strong>14\\text{ u}</strong> ($-CH_2-$)</li>
                <li><strong>Butanol ($C_4H_9OH$)</strong>: Mass $= 4(12) + 10(1) + 16 = 74\\text{ u}$ &rarr; Difference $= 74 - 60 = <strong>14\\text{ u}</strong> ($-CH_2-$)</li>
            </ul>
        </div>

        <!-- ========================================== -->
        <!-- SECTION 10: IUPAC NOMENCLATURE             -->
        <!-- ========================================== -->
        <h2>10. IUPAC Nomenclature of Carbon Compounds</h2>
        <p>The International Union of Pure and Applied Chemistry (IUPAC) prescribes systematic rules for naming carbon compounds:</p>

        <div class="blue-box"><span class="box-label">4-Step Master Naming System</span>
            <ol>
                <li><strong>Step 1 (Find Word Root):</strong> Count the longest continuous carbon chain containing the principal functional group:
                    <br>&bull; 1 C: <em>Meth-</em> | 2 C: <em>Eth-</em> | 3 C: <em>Prop-</em> | 4 C: <em>But-</em> | 5 C: <em>Pent-</em> | 6 C: <em>Hex-</em>
                </li>
                <li><strong>Step 2 (Determine Primary Suffix):</strong> Inspect carbon-carbon bonds:
                    <br>&bull; All single bonds: <em>&minus;ane</em> | One double bond: <em>&minus;ene</em> | One triple bond: <em>&minus;yne</em>
                </li>
                <li><strong>Step 3 (Attach Secondary Suffix / Prefix):</strong>
                    <br>&bull; Alcohol: <strong>&minus;ol</strong> | Aldehyde: <strong>&minus;al</strong> | Ketone: <strong>&minus;one</strong> | Carboxylic Acid: <strong>&minus;oic acid</strong>
                    <br>&bull; Halogens: Prefixed as <strong>Chloro&minus;</strong>, <strong>Bromo&minus;</strong>, <strong>Iodo&minus;</strong>.
                </li>
                <li><strong>Step 4 (Vowel Elision Rule):</strong> If the functional group suffix begins with a vowel ($a, e, i, o, u$), the terminal <strong>'e'</strong> of the primary suffix is dropped!
                    <br><em>Examples:</em>
                    <br>&bull; Propane + ol &rarr; <strong>Propanol</strong> (not Propaneol)
                    <br>&bull; Propane + al &rarr; <strong>Propanal</strong>
                    <br>&bull; Propane + one &rarr; <strong>Propanone</strong>
                    <br>&bull; Propane + oic acid &rarr; <strong>Propanoic acid</strong>
                </li>
            </ol>
        </div>

        <div class="vardaan-table-container">
            <table class="vardaan-table">
                <thead>
                    <tr>
                        <th>Molecular Formula</th>
                        <th>Condensed Structural Formula</th>
                        <th>IUPAC Name</th>
                        <th>Common Name</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><td>$HCHO$</td><td>$H-CHO$</td><td><strong>Methanal</strong></td><td>Formaldehyde</td></tr>
                    <tr><td>$CH_3CHO$</td><td>$CH_3-CHO$</td><td><strong>Ethanal</strong></td><td>Acetaldehyde</td></tr>
                    <tr><td>$CH_3OH$</td><td>$CH_3-OH$</td><td><strong>Methanol</strong></td><td>Wood alcohol</td></tr>
                    <tr><td>$C_2H_5OH$</td><td>$CH_3-CH_2-OH$</td><td><strong>Ethanol</strong></td><td>Ethyl alcohol</td></tr>
                    <tr><td>$HCOOH$</td><td>$H-COOH$</td><td><strong>Methanoic acid</strong></td><td>Formic acid</td></tr>
                    <tr><td>$CH_3COOH$</td><td>$CH_3-COOH$</td><td><strong>Ethanoic acid</strong></td><td>Acetic acid</td></tr>
                    <tr><td>$CH_3COCH_3$</td><td>$CH_3-CO-CH_3$</td><td><strong>Propanone</strong></td><td>Acetone</td></tr>
                    <tr><td>$CH_3CH_2COCH_3$</td><td>$CH_3-CH_2-CO-CH_3$</td><td><strong>Butanone</strong></td><td>Ethyl methyl ketone</td></tr>
                    <tr><td>$C_2H_4$</td><td>$CH_2=CH_2$</td><td><strong>Ethene</strong></td><td>Ethylene</td></tr>
                    <tr><td>$C_2H_2$</td><td>$CH \\equiv CH$</td><td><strong>Ethyne</strong></td><td>Acetylene</td></tr>
                    <tr><td>$CH_3Cl$</td><td>$CH_3-Cl$</td><td><strong>Chloromethane</strong></td><td>Methyl chloride</td></tr>
                    <tr><td>$C_2H_5Br$</td><td>$CH_3-CH_2-Br$</td><td><strong>Bromoethane</strong></td><td>Ethyl bromide</td></tr>
                </tbody>
            </table>
        </div>
    '''
    return (html
        .replace('__SVG_ETHANE__', make_svgs.get_svg_ethane())
        .replace('__SVG_ETHENE__', make_svgs.get_svg_ethene())
        .replace('__SVG_ETHYNE__', make_svgs.get_svg_ethyne())
        .replace('__SVG_ISOMERS_BUTANE__', make_svgs.get_svg_isomers_butane())
        .replace('__SVG_ISOMERS_PENTANE__', make_svgs.get_svg_isomers_pentane())
        .replace('__SVG_CYCLIC__', make_svgs.get_svg_cyclic())
        .replace('__SVG_FUNCTIONAL_GROUPS__', make_svgs.get_svg_functional_groups())
    )
