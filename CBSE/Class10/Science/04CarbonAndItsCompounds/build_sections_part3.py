"""
build_sections_part3.py - Sections 11 and 12 of Chapter 4
"""
import make_svgs

def get_sections_11_and_12():
    html = r'''
        <!-- ========================================== -->
        <!-- SECTION 11: CHEMICAL PROPERTIES            -->
        <!-- ========================================== -->
        <h2>11. Chemical Properties of Carbon Compounds</h2>
        <p>Carbon compounds exhibit four fundamental categories of chemical reactions:</p>

        <!-- 1. COMBUSTION -->
        <h3>1. Combustion Reactions (Complete vs Incomplete)</h3>
        <p>All carbon compounds burn in excess oxygen (air) to produce <strong>Carbon Dioxide ($CO_2$)</strong>, <strong>Water ($H_2O$)</strong>, and release large amounts of <strong>Heat and Light</strong>. Hence, hydrocarbons are our primary fuels:</p>
        <ul>
            <li><strong>Carbon:</strong> $C + O_2 \\rightarrow CO_2 + \\text{Heat and Light}$</li>
            <li><strong>Methane:</strong> $CH_4 + 2O_2 \\rightarrow CO_2 + 2H_2O + \\text{Heat and Light}$</li>
            <li><strong>Ethanol:</strong> $C_2H_5OH + 3O_2 \\rightarrow 2CO_2 + 3H_2O + \\text{Heat and Light}$</li>
        </ul>

        <div class="activity-box"><span class="activity-label">Activity 4.3 &amp; 4.4: Nature of Flame &amp; Smoke</span>
            <p><strong>Observations:</strong></p>
            <ul>
                <li><strong>Saturated Hydrocarbons (e.g., LPG, Methane):</strong> Burn with a <strong>clean, non-luminous blue flame</strong> without smoke, because the percentage of carbon is comparatively low and gets completely oxidized.</li>
                <li><strong>Unsaturated Hydrocarbons (e.g., Naphthalene, Camphor, Ethene, Ethyne):</strong> Burn with a <strong>yellow, luminous, sooty flame</strong> producing dense black smoke that deposits unburnt carbon particles (soot) on a cold metal plate held above the flame.</li>
                <li><strong>Limiting Air Supply:</strong> If the air inlets of a Bunsen burner or gas stove get choked with dust or soot, incomplete combustion occurs, producing a yellow sooty flame and blackening the bottoms of cooking vessels.</li>
            </ul>
        </div>

        <div class="yellow-box"><span class="box-label">Science Trivia (NCERT Do You Know?)</span>
            <h3>Why do Substances Burn With or Without a Flame?</h3>
            <p>A <strong>flame</strong> is only produced when <strong>gaseous substances</strong> burn. When wood or candle wax burns, heat vaporizes the volatile organic substances, which then mix with oxygen and burn as a luminous flame. Charcoal or coal, after the initial volatile gases escape, has no vapors left; it simply <strong>glows red</strong> and radiates heat without producing any flame!</p>
        </div>

        <!-- 2. OXIDATION -->
        <h3>2. Oxidation Reactions</h3>
        <p>While combustion is complete and destructive oxidation to $CO_2$, alcohols can undergo <strong>controlled catalytic oxidation</strong> to form carboxylic acids using powerful oxidizing agents:</p>

        <div class="formula-badge">CH<sub>3</sub>CH<sub>2</sub>OH (Ethanol) &xrightarrow[\text{OR Acidified } K_2Cr_2O_7 + \Delta]{\text{Alkaline } KMnO_4 + \Delta} CH<sub>3</sub>COOH (Ethanoic Acid)</div>

        <div class="activity-box"><span class="activity-label">Activity 4.5: Oxidation of Ethanol</span>
            <p><strong>Procedure:</strong> Warm ethanol gently in a water bath and add 5% alkaline $KMnO_4$ drop-by-drop.</p>
            <p><strong>Observation:</strong> Initially, the deep purple/pink color of $KMnO_4$ <strong>disappears</strong> because it is consumed in oxidizing ethanol to ethanoic acid. When all ethanol has reacted, adding excess $KMnO_4$ causes the purple color to persist.</p>
            <p><strong>Oxidizing Agents:</strong> Substances capable of adding oxygen or removing hydrogen from other substances are called <strong>Oxidizing Agents</strong> (e.g., Alkaline $KMnO_4$, Acidified $K_2Cr_2O_7$).</p>
        </div>

        <!-- 3. ADDITION REACTION -->
        <h3>3. Addition Reactions (Catalytic Hydrogenation)</h3>
        <p><strong>Definition:</strong> Reactions in which an unsaturated hydrocarbon (alkene or alkyne) adds atoms or groups across its double or triple bond to yield a saturated single-bonded compound without loss of any existing atoms are called <strong>Addition Reactions</strong>.</p>

        <div class="blue-box"><span class="box-label">Industrial Application</span>
            <h3>Hydrogenation of Vegetable Oils</h3>
            <p>Vegetable oils (like sunflower, mustard, groundnut oil) contain <strong>long unsaturated carbon chains</strong> with double bonds. When hydrogen gas ($H_2$) is bubbled through liquid oil at $200^\circ\\text{C}$ in the presence of a <strong>finely divided Nickel ($Ni$) or Palladium ($Pd$) catalyst</strong>, the double bonds break open, adding hydrogen to form solid <strong>saturated fats (Vanaspati Ghee / Margarine)</strong>:</p>
            <div class="formula-badge">R<sub>2</sub>C = CR<sub>2</sub> (Liquid Unsaturated Oil) + H<sub>2</sub> &xrightarrow{Ni \text{ catalyst, } 473\text{ K}} R<sub>2</sub>CH &minus; CHR<sub>2</sub> (Solid Saturated Fat)</div>
            <p><strong>Health Angle (CBSE Board Question):</strong> Vegetable oils with unsaturated fatty acids are healthy and lower bad cholesterol. Animal fats and hydrogenated vanaspati ghee contain saturated fatty acids which are harmful to cardiovascular health.</p>
        </div>

        <div class="green-box"><span class="box-label">Chemical Test: Saturated vs Unsaturated Hydrocarbons</span>
            <p><strong>The Bromine Water Test:</strong></p>
            <ul>
                <li><strong>Unsaturated Hydrocarbons (Alkenes &amp; Alkynes):</strong> Rapidly <strong>decolorize</strong> the reddish-brown color of bromine water ($Br_2\\text{ in } CCl_4$) due to addition of bromine across the double/triple bond.</li>
                <li><strong>Saturated Hydrocarbons (Alkanes):</strong> Do <strong>NOT</strong> decolorize bromine water under ordinary conditions.</li>
            </ul>
        </div>

        <!-- 4. SUBSTITUTION REACTION -->
        <h3>4. Substitution Reactions</h3>
        <p><strong>Definition:</strong> A reaction in which one atom or group of atoms in a molecule is directly replaced (substituted) by another atom or group without changing the remaining molecular framework is called a <strong>Substitution Reaction</strong>.</p>
        <p>Saturated hydrocarbons (alkanes) are generally inert. However, in the presence of <strong>sunlight (diffused UV light)</strong>, chlorine reacts very rapidly with methane, substituting hydrogen atoms one by one:</p>
        <div class="formula-badge">CH<sub>4</sub> + Cl<sub>2</sub> &xrightarrow{h\nu \text{ (Sunlight)}} CH<sub>3</sub>Cl (Chloromethane) + HCl</div>
        <p>Upon continued exposure to excess chlorine, successive substitution yields dichloromethane ($CH_2Cl_2$), trichloromethane ($CHCl_3$ - chloroform), and tetrachloromethane ($CCl_4$ - carbon tetrachloride).</p>

        <!-- ========================================== -->
        <!-- SECTION 12: ETHANOL AND ETHANOIC ACID      -->
        <!-- ========================================== -->
        <h2>12. Two Commercially Significant Compounds: Ethanol and Ethanoic Acid</h2>
        <p>CBSE consistently tests the comparative physical and chemical behavior of these two organic compounds:</p>

        __SVG_REACTION_CHART__

        <h3>A. Ethanol ($C_2H_5OH$ - Commonly Known as Alcohol)</h3>
        <p><strong>Physical Properties:</strong></p>
        <ul>
            <li>Colorless, volatile liquid with a sweet, pleasant alcoholic odor and burning taste.</li>
            <li>Boiling point: <strong>351 K ($78^\circ\\text{C}$)</strong>; Freezing point: <strong>156 K (&minus;$117^\circ\\text{C}$)</strong>.</li>
            <li>Completely miscible with water in all proportions due to hydrogen bonding.</li>
            <li><strong>Neutral to litmus</strong>: Does NOT change the color of red or blue litmus paper.</li>
        </ul>

        <div class="activity-box"><span class="activity-label">Activity 4.6: Reaction of Ethanol with Sodium Metal</span>
            <p><strong>Observation:</strong> Drop a tiny piece of dry Sodium metal into absolute ethanol in a dry test tube. Vigorous effervescence is observed as <strong>Hydrogen gas ($H_2$)</strong> is evolved. The gas burns with a characteristic <strong>'Pop' sound</strong> when tested with a burning splinter:</p>
            <div class="formula-badge">2CH<sub>3</sub>CH<sub>2</sub>OH + 2Na &rarr; 2CH<sub>3</sub>CH<sub>2</sub>O<sup>&minus;</sup>Na<sup>+</sup> (Sodium Ethoxide) + H<sub>2</sub>&uarr;</div>
        </div>

        <div class="blue-box"><span class="box-label">Acid-Catalyzed Dehydration</span>
            <h3>Dehydration of Ethanol to Ethene</h3>
            <p>When ethanol is heated at <strong>443 K ($170^\circ\\text{C}$)</strong> with excess <strong>Concentrated Sulphuric Acid ($H_2SO_4$)</strong>, it undergoes intramolecular dehydration, losing a water molecule to form <strong>Ethene</strong>:</p>
            <div class="formula-badge">CH<sub>3</sub>CH<sub>2</sub>OH &xrightarrow{\text{Hot Conc. } H_2SO_4 \text{ at } 443\text{ K}} CH<sub>2</sub>=CH<sub>2</sub> (Ethene) + H<sub>2</sub>O</div>
            <p><strong>Role of Concentrated $H_2SO_4$:</strong> It acts as a powerful <strong>Dehydrating Agent</strong> which strips water molecules from ethanol.</p>
        </div>

        <div class="pink-box"><span class="box-label">Toxicology &amp; Social Issues</span>
            <h3>How do Alcohols Affect Living Beings?</h3>
            <ul>
                <li><strong>Ethanol Toxicity:</strong> Large intake of ethanol depresses the Central Nervous System (CNS), slows metabolic processes, impairs judgment, timing, and muscular coordination, and leads to stupor. Long-term abuse causes cirrhosis of the liver and cardiovascular failure.</li>
                <li><strong>Methanol Poisoning (Lethal!):</strong> Unlike ethanol, ingesting even small quantities (~10 mL) of <strong>Methanol ($CH_3OH$)</strong> can cause blindness or death! In the liver, methanol is rapidly oxidized to <strong>Methanal (Formaldehyde)</strong>. Methanal instantly coagulates cellular protoplasm (like boiling an egg) and destroys the optic nerve, causing permanent blindness.</li>
                <li><strong>Denatured Alcohol:</strong> To prevent the misuse of industrial tax-free alcohol for drinking purposes, it is rendered poisonous by adding <strong>Methanol (5%), Pyridine, and Copper Sulphate (blue dye)</strong> so it can be identified easily. This mixture is called <strong>Denatured Alcohol</strong>.</li>
            </ul>
        </div>

        <h3>B. Ethanoic Acid ($CH_3COOH$ - Commonly Known as Acetic Acid)</h3>
        <p><strong>Physical Properties:</strong></p>
        <ul>
            <li>Colorless, corrosive liquid with a pungent, vinegar-like smell and sour taste.</li>
            <li>Boiling point: <strong>391 K ($118^\circ\\text{C}$)</strong>.</li>
            <li><strong>Vinegar:</strong> A <strong>5% to 8% solution of acetic acid in water</strong> is called Vinegar, widely used as a food preservative in pickles.</li>
            <li><strong>Glacial Acetic Acid:</strong> The melting point of pure ethanoic acid is <strong>290 K ($17^\circ\\text{C}$)</strong>. In cold climates or winter, it freezes into ice-like crystals, which is why it is called <em>Glacial Acetic Acid</em>.</li>
            <li><strong>Acidic Nature:</strong> It is a <strong>weak carboxylic acid</strong> (pH $\\approx 3-4$). It turns blue litmus paper red, but does NOT ionize completely like mineral acids ($HCl, H_2SO_4$).</li>
        </ul>

        <div class="activity-box"><span class="activity-label">Activity 4.8: The Esterification Reaction</span>
            <p><strong>Procedure:</strong> Mix 1 mL absolute ethanol and 1 mL glacial acetic acid with 2-3 drops of concentrated $H_2SO_4$ in a test tube. Warm gently in a water bath for 5 minutes. Pour the mixture into a beaker containing water and smell.</p>
            <p><strong>Observation:</strong> A pleasant, sweet, <strong>fruity aroma</strong> is detected due to the formation of an <strong>Ester (Ethyl Ethanoate)</strong>:</p>
            <div class="formula-badge">CH<sub>3</sub>COOH (Ethanoic acid) + C<sub>2</sub>H<sub>5</sub>OH (Ethanol) &xrightleftharpoons{\text{Acid catalyst } (H_2SO_4)} CH<sub>3</sub>COOC<sub>2</sub>H<sub>5</sub> (Ethyl ethanoate) + H<sub>2</sub>O</div>
            <p><strong>Uses of Esters:</strong> Used extensively in perfumes, artificial flavoring essences for confectionery and ice creams, and industrial solvents.</p>
        </div>

        <div class="image-placeholder">
            <div class="placeholder-icon">&#128247;</div>
            <div class="placeholder-title">[Image Placeholder: Activity 4.8 Esterification Water Bath Setup]</div>
            <div class="placeholder-desc">Apparatus showing test tube with ethanol + ethanoic acid + conc. H2SO4 heated inside a water bath beaker on a tripod stand with wire gauze.</div>
        </div>

        <div class="yellow-box"><span class="box-label">Key Reaction</span>
            <h3>Saponification (Alkaline Hydrolysis of Esters)</h3>
            <p>When an ester is heated with a strong alkali like Sodium Hydroxide ($NaOH$), it hydrolyzes back to form the <strong>Alcohol</strong> and the <strong>Sodium salt of the Carboxylic Acid</strong>. This reaction is called <strong>Saponification</strong> because it is the fundamental process used in soap manufacture:</p>
            <div class="formula-badge">CH<sub>3</sub>COOC<sub>2</sub>H<sub>5</sub> + NaOH &rarr; CH<sub>3</sub>COONa (Sodium Ethanoate) + C<sub>2</sub>H<sub>5</sub>OH (Ethanol)</div>
        </div>

        <div class="activity-box"><span class="activity-label">Activity 4.9: Reaction with Carbonates &amp; Bicarbonates</span>
            <p><strong>Procedure:</strong> Add dilute ethanoic acid to Sodium Carbonate ($Na_2CO_3$) or Sodium Hydrogen Carbonate ($NaHCO_3$) in a test tube. Pass the evolved gas through freshly prepared Lime Water.</p>
            <p><strong>Observation:</strong> Brisk effervescence occurs with the evolution of a colorless, odorless gas ($CO_2$) that turns lime water <strong>milky</strong>:</p>
            <div class="formula-badge">2CH<sub>3</sub>COOH + Na<sub>2</sub>CO<sub>3</sub> &rarr; 2CH<sub>3</sub>COONa + H<sub>2</sub>O + CO<sub>2</sub>&uarr;</div>
            <div class="formula-badge">CH<sub>3</sub>COOH + NaHCO<sub>3</sub> &rarr; CH<sub>3</sub>COONa + H<sub>2</sub>O + CO<sub>2</sub>&uarr;</div>
            <p><strong>The Golden Test (Distinguishing Alcohol &amp; Carboxylic Acid):</strong> Ethanoic acid reacts with $NaHCO_3$ with <strong>brisk effervescence of $CO_2$</strong>, whereas Ethanol does <strong>NOT</strong> react with carbonates or bicarbonates!</p>
        </div>
    '''
    return html.replace('__SVG_REACTION_CHART__', make_svgs.get_svg_reaction_chart())
