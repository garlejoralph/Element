from flask import Flask, render_template, jsonify, request
import random
import json

app = Flask(__name__)

# Periodic table 118 elements
ELEMENTS = {
    1: {"symbol": "H", "name": "Hydrogen", "group": 1, "period": 1, "category": "Nonmetal"},
    2: {"symbol": "He", "name": "Helium", "group": 18, "period": 1, "category": "Noble Gas"},
    3: {"symbol": "Li", "name": "Lithium", "group": 1, "period": 2, "category": "Alkali Metal"},
    4: {"symbol": "Be", "name": "Beryllium", "group": 2, "period": 2, "category": "Alkaline Earth Metal"},
    5: {"symbol": "B", "name": "Boron", "group": 13, "period": 2, "category": "Metalloid"},
    6: {"symbol": "C", "name": "Carbon", "group": 14, "period": 2, "category": "Nonmetal"},
    7: {"symbol": "N", "name": "Nitrogen", "group": 15, "period": 2, "category": "Nonmetal"},
    8: {"symbol": "O", "name": "Oxygen", "group": 16, "period": 2, "category": "Nonmetal"},
    9: {"symbol": "F", "name": "Fluorine", "group": 17, "period": 2, "category": "Halogen"},
    10: {"symbol": "Ne", "name": "Neon", "group": 18, "period": 2, "category": "Noble Gas"},
    11: {"symbol": "Na", "name": "Sodium", "group": 1, "period": 3, "category": "Alkali Metal"},
    12: {"symbol": "Mg", "name": "Magnesium", "group": 2, "period": 3, "category": "Alkaline Earth Metal"},
    13: {"symbol": "Al", "name": "Aluminum", "group": 13, "period": 3, "category": "Post-transition Metal"},
    14: {"symbol": "Si", "name": "Silicon", "group": 14, "period": 3, "category": "Metalloid"},
    15: {"symbol": "P", "name": "Phosphorus", "group": 15, "period": 3, "category": "Nonmetal"},
    16: {"symbol": "S", "name": "Sulfur", "group": 16, "period": 3, "category": "Nonmetal"},
    17: {"symbol": "Cl", "name": "Chlorine", "group": 17, "period": 3, "category": "Halogen"},
    18: {"symbol": "Ar", "name": "Argon", "group": 18, "period": 3, "category": "Noble Gas"},
    19: {"symbol": "K", "name": "Potassium", "group": 1, "period": 4, "category": "Alkali Metal"},
    20: {"symbol": "Ca", "name": "Calcium", "group": 2, "period": 4, "category": "Alkaline Earth Metal"},
    21: {"symbol": "Sc", "name": "Scandium", "group": 3, "period": 4, "category": "Transition Metal"},
    22: {"symbol": "Ti", "name": "Titanium", "group": 4, "period": 4, "category": "Transition Metal"},
    23: {"symbol": "V", "name": "Vanadium", "group": 5, "period": 4, "category": "Transition Metal"},
    24: {"symbol": "Cr", "name": "Chromium", "group": 6, "period": 4, "category": "Transition Metal"},
    25: {"symbol": "Mn", "name": "Manganese", "group": 7, "period": 4, "category": "Transition Metal"},
    26: {"symbol": "Fe", "name": "Iron", "group": 8, "period": 4, "category": "Transition Metal"},
    27: {"symbol": "Co", "name": "Cobalt", "group": 9, "period": 4, "category": "Transition Metal"},
    28: {"symbol": "Ni", "name": "Nickel", "group": 10, "period": 4, "category": "Transition Metal"},
    29: {"symbol": "Cu", "name": "Copper", "group": 11, "period": 4, "category": "Transition Metal"},
    30: {"symbol": "Zn", "name": "Zinc", "group": 12, "period": 4, "category": "Transition Metal"},
    31: {"symbol": "Ga", "name": "Gallium", "group": 13, "period": 4, "category": "Post-transition Metal"},
    32: {"symbol": "Ge", "name": "Germanium", "group": 14, "period": 4, "category": "Metalloid"},
    33: {"symbol": "As", "name": "Arsenic", "group": 15, "period": 4, "category": "Metalloid"},
    34: {"symbol": "Se", "name": "Selenium", "group": 16, "period": 4, "category": "Nonmetal"},
    35: {"symbol": "Br", "name": "Bromine", "group": 17, "period": 4, "category": "Halogen"},
    36: {"symbol": "Kr", "name": "Krypton", "group": 18, "period": 4, "category": "Noble Gas"},
    37: {"symbol": "Rb", "name": "Rubidium", "group": 1, "period": 5, "category": "Alkali Metal"},
    38: {"symbol": "Sr", "name": "Strontium", "group": 2, "period": 5, "category": "Alkaline Earth Metal"},
    39: {"symbol": "Y", "name": "Yttrium", "group": 3, "period": 5, "category": "Transition Metal"},
    40: {"symbol": "Zr", "name": "Zirconium", "group": 4, "period": 5, "category": "Transition Metal"},
    41: {"symbol": "Nb", "name": "Niobium", "group": 5, "period": 5, "category": "Transition Metal"},
    42: {"symbol": "Mo", "name": "Molybdenum", "group": 6, "period": 5, "category": "Transition Metal"},
    43: {"symbol": "Tc", "name": "Technetium", "group": 7, "period": 5, "category": "Transition Metal"},
    44: {"symbol": "Ru", "name": "Ruthenium", "group": 8, "period": 5, "category": "Transition Metal"},
    45: {"symbol": "Rh", "name": "Rhodium", "group": 9, "period": 5, "category": "Transition Metal"},
    46: {"symbol": "Pd", "name": "Palladium", "group": 10, "period": 5, "category": "Transition Metal"},
    47: {"symbol": "Ag", "name": "Silver", "group": 11, "period": 5, "category": "Transition Metal"},
    48: {"symbol": "Cd", "name": "Cadmium", "group": 12, "period": 5, "category": "Transition Metal"},
    49: {"symbol": "In", "name": "Indium", "group": 13, "period": 5, "category": "Post-transition Metal"},
    50: {"symbol": "Sn", "name": "Tin", "group": 14, "period": 5, "category": "Post-transition Metal"},
    51: {"symbol": "Sb", "name": "Antimony", "group": 15, "period": 5, "category": "Metalloid"},
    52: {"symbol": "Te", "name": "Tellurium", "group": 16, "period": 5, "category": "Metalloid"},
    53: {"symbol": "I", "name": "Iodine", "group": 17, "period": 5, "category": "Halogen"},
    54: {"symbol": "Xe", "name": "Xenon", "group": 18, "period": 5, "category": "Noble Gas"},
    55: {"symbol": "Cs", "name": "Cesium", "group": 1, "period": 6, "category": "Alkali Metal"},
    56: {"symbol": "Ba", "name": "Barium", "group": 2, "period": 6, "category": "Alkaline Earth Metal"},
    57: {"symbol": "La", "name": "Lanthanum", "group": 3, "period": 6, "category": "Lanthanide"},
    58: {"symbol": "Ce", "name": "Cerium", "group": 3, "period": 6, "category": "Lanthanide"},
    59: {"symbol": "Pr", "name": "Praseodymium", "group": 3, "period": 6, "category": "Lanthanide"},
    60: {"symbol": "Nd", "name": "Neodymium", "group": 3, "period": 6, "category": "Lanthanide"},
    61: {"symbol": "Pm", "name": "Promethium", "group": 3, "period": 6, "category": "Lanthanide"},
    62: {"symbol": "Sm", "name": "Samarium", "group": 3, "period": 6, "category": "Lanthanide"},
    63: {"symbol": "Eu", "name": "Europium", "group": 3, "period": 6, "category": "Lanthanide"},
    64: {"symbol": "Gd", "name": "Gadolinium", "group": 3, "period": 6, "category": "Lanthanide"},
    65: {"symbol": "Tb", "name": "Terbium", "group": 3, "period": 6, "category": "Lanthanide"},
    66: {"symbol": "Dy", "name": "Dysprosium", "group": 3, "period": 6, "category": "Lanthanide"},
    67: {"symbol": "Ho", "name": "Holmium", "group": 3, "period": 6, "category": "Lanthanide"},
    68: {"symbol": "Er", "name": "Erbium", "group": 3, "period": 6, "category": "Lanthanide"},
    69: {"symbol": "Tm", "name": "Thulium", "group": 3, "period": 6, "category": "Lanthanide"},
    70: {"symbol": "Yb", "name": "Ytterbium", "group": 3, "period": 6, "category": "Lanthanide"},
    71: {"symbol": "Lu", "name": "Lutetium", "group": 3, "period": 6, "category": "Lanthanide"},
    72: {"symbol": "Hf", "name": "Hafnium", "group": 4, "period": 6, "category": "Transition Metal"},
    73: {"symbol": "Ta", "name": "Tantalum", "group": 5, "period": 6, "category": "Transition Metal"},
    74: {"symbol": "W", "name": "Tungsten", "group": 6, "period": 6, "category": "Transition Metal"},
    75: {"symbol": "Re", "name": "Rhenium", "group": 7, "period": 6, "category": "Transition Metal"},
    76: {"symbol": "Os", "name": "Osmium", "group": 8, "period": 6, "category": "Transition Metal"},
    77: {"symbol": "Ir", "name": "Iridium", "group": 9, "period": 6, "category": "Transition Metal"},
    78: {"symbol": "Pt", "name": "Platinum", "group": 10, "period": 6, "category": "Transition Metal"},
    79: {"symbol": "Au", "name": "Gold", "group": 11, "period": 6, "category": "Transition Metal"},
    80: {"symbol": "Hg", "name": "Mercury", "group": 12, "period": 6, "category": "Transition Metal"},
    81: {"symbol": "Tl", "name": "Thallium", "group": 13, "period": 6, "category": "Post-transition Metal"},
    82: {"symbol": "Pb", "name": "Lead", "group": 14, "period": 6, "category": "Post-transition Metal"},
    83: {"symbol": "Bi", "name": "Bismuth", "group": 15, "period": 6, "category": "Post-transition Metal"},
    84: {"symbol": "Po", "name": "Polonium", "group": 16, "period": 6, "category": "Metalloid"},
    85: {"symbol": "At", "name": "Astatine", "group": 17, "period": 6, "category": "Halogen"},
    86: {"symbol": "Rn", "name": "Radon", "group": 18, "period": 6, "category": "Noble Gas"},
    87: {"symbol": "Fr", "name": "Francium", "group": 1, "period": 7, "category": "Alkali Metal"},
    88: {"symbol": "Ra", "name": "Radium", "group": 2, "period": 7, "category": "Alkaline Earth Metal"},
    89: {"symbol": "Ac", "name": "Actinium", "group": 3, "period": 7, "category": "Actinide"},
    90: {"symbol": "Th", "name": "Thorium", "group": 3, "period": 7, "category": "Actinide"},
    91: {"symbol": "Pa", "name": "Protactinium", "group": 3, "period": 7, "category": "Actinide"},
    92: {"symbol": "U", "name": "Uranium", "group": 3, "period": 7, "category": "Actinide"},
    93: {"symbol": "Np", "name": "Neptunium", "group": 3, "period": 7, "category": "Actinide"},
    94: {"symbol": "Pu", "name": "Plutonium", "group": 3, "period": 7, "category": "Actinide"},
    95: {"symbol": "Am", "name": "Americium", "group": 3, "period": 7, "category": "Actinide"},
    96: {"symbol": "Cm", "name": "Curium", "group": 3, "period": 7, "category": "Actinide"},
    97: {"symbol": "Bk", "name": "Berkelium", "group": 3, "period": 7, "category": "Actinide"},
    98: {"symbol": "Cf", "name": "Californium", "group": 3, "period": 7, "category": "Actinide"},
    99: {"symbol": "Es", "name": "Einsteinium", "group": 3, "period": 7, "category": "Actinide"},
    100: {"symbol": "Fm", "name": "Fermium", "group": 3, "period": 7, "category": "Actinide"},
    101: {"symbol": "Md", "name": "Mendelevium", "group": 3, "period": 7, "category": "Actinide"},
    102: {"symbol": "No", "name": "Nobelium", "group": 3, "period": 7, "category": "Actinide"},
    103: {"symbol": "Lr", "name": "Lawrencium", "group": 3, "period": 7, "category": "Actinide"},
    104: {"symbol": "Rf", "name": "Rutherfordium", "group": 4, "period": 7, "category": "Transition Metal"},
    105: {"symbol": "Db", "name": "Dubnium", "group": 5, "period": 7, "category": "Transition Metal"},
    106: {"symbol": "Sg", "name": "Seaborgium", "group": 6, "period": 7, "category": "Transition Metal"},
    107: {"symbol": "Bh", "name": "Bohrium", "group": 7, "period": 7, "category": "Transition Metal"},
    108: {"symbol": "Hs", "name": "Hassium", "group": 8, "period": 7, "category": "Transition Metal"},
    109: {"symbol": "Mt", "name": "Meitnerium", "group": 9, "period": 7, "category": "Transition Metal"},
    110: {"symbol": "Ds", "name": "Darmstadtium", "group": 10, "period": 7, "category": "Transition Metal"},
    111: {"symbol": "Rg", "name": "Roentgenium", "group": 11, "period": 7, "category": "Transition Metal"},
    112: {"symbol": "Cn", "name": "Copernicium", "group": 12, "period": 7, "category": "Transition Metal"},
    113: {"symbol": "Nh", "name": "Nihonium", "group": 13, "period": 7, "category": "Post-transition Metal"},
    114: {"symbol": "Fl", "name": "Flerovium", "group": 14, "period": 7, "category": "Post-transition Metal"},
    115: {"symbol": "Mc", "name": "Moscovium", "group": 15, "period": 7, "category": "Post-transition Metal"},
    116: {"symbol": "Lv", "name": "Livermorium", "group": 16, "period": 7, "category": "Post-transition Metal"},
    117: {"symbol": "Ts", "name": "Tennessine", "group": 17, "period": 7, "category": "Halogen"},
    118: {"symbol": "Og", "name": "Oganesson", "group": 18, "period": 7, "category": "Noble Gas"}
}

def get_difficulty_settings(difficulty):
    settings = {
        'easy': {'questions': 30, 'hints': 4, 'choices': 4},
        'medium': {'questions': 30, 'hints': 3, 'choices': 4},
        'hard': {'questions': 30, 'hints': 2, 'choices': 6}
    }
    return settings.get(difficulty, settings['medium'])

# Element combinations data
ELEMENT_COMBINATIONS = {
    'H+O': {
        'formula': 'H₂O',
        'name': 'Water',
        'definition': 'Water is the most abundant substance on Earth and essential for all known forms of life.',
        'origin': 'Water has existed on Earth for over 4 billion years, forming from volcanic steam and cometary impacts.',
        'fun_fact': 'A single water molecule can form up to 4 hydrogen bonds with other water molecules!'
    },
    'Na+Cl': {
        'formula': 'NaCl',
        'name': 'Salt (Sodium Chloride)',
        'definition': 'Sodium chloride is an ionic compound that forms the mineral halite, commonly known as table salt.',
        'origin': 'Salt has been used by humans since prehistoric times, with evidence of salt mining dating back to 6000 BC.',
        'fun_fact': 'Your body contains about 250 grams of salt - essential for nerve function and muscle contraction!'
    },
    'C+O': {
        'formula': 'CO₂',
        'name': 'Carbon Dioxide',
        'definition': 'Carbon dioxide is a colorless gas with a faint sharp odor and a sour taste.',
        'origin': 'CO₂ has been present in Earth\'s atmosphere since the planet formed, with concentrations varying over geological time.',
        'fun_fact': 'Carbon dioxide is used by plants during photosynthesis to create oxygen and glucose!'
    },
    'H+Cl': {
        'formula': 'HCl',
        'name': 'Hydrochloric Acid',
        'definition': 'Hydrochloric acid is a strong corrosive acid found naturally in gastric acid.',
        'origin': 'First discovered by the 13th-century alchemist Jabir ibn Hayyan.',
        'fun_fact': 'Your stomach produces 1-2 liters of HCl daily to help digest food!'
    },
    'Fe+O': {
        'formula': 'Fe₂O₃',
        'name': 'Iron(III) Oxide (Rust)',
        'definition': 'Iron(III) oxide is the inorganic compound with the formula Fe₂O₃, commonly known as rust.',
        'origin': 'Rust forms when iron reacts with oxygen and moisture, a process that has occurred since iron was first exposed to air.',
        'fun_fact': 'The Statue of Liberty gets its green color from copper oxide, not rust!'
    },
    'N+O': {
        'formula': 'NO₂',
        'name': 'Nitrogen Dioxide',
        'definition': 'Nitrogen dioxide is a reddish-brown gas with a characteristic sharp, biting odor.',
        'origin': 'Forms naturally during lightning strikes and volcanic eruptions.',
        'fun_fact': 'NO₂ is one of the main air pollutants that contributes to smog formation!'
    },
    'S+O': {
        'formula': 'SO₂',
        'name': 'Sulfur Dioxide',
        'definition': 'Sulfur dioxide is a toxic gas with a suffocating, irritating odor.',
        'origin': 'Released naturally from volcanic eruptions and geothermal vents.',
        'fun_fact': 'SO₂ is used as a preservative in wine to prevent bacterial growth!'
    },
    'Ca+O': {
        'formula': 'CaO',
        'name': 'Calcium Oxide (Quicklime)',
        'definition': 'Calcium oxide is a white, caustic, alkaline crystalline solid at room temperature.',
        'origin': 'Used by ancient Romans in cement production over 2000 years ago.',
        'fun_fact': 'When water is added to quicklime, it releases enough heat to boil water!'
    },
    'Mg+O': {
        'formula': 'MgO',
        'name': 'Magnesium Oxide',
        'definition': 'Magnesium oxide is a white solid mineral that occurs naturally as periclase.',
        'origin': 'First isolated in 1755 by Joseph Black.',
        'fun_fact': 'MgO is used to make refractory bricks that can withstand temperatures over 2000°C!'
    },
    'C+H': {
        'formula': 'CH₄',
        'name': 'Methane',
        'definition': 'Methane is a chemical compound with the chemical formula CH₄, the simplest alkane.',
        'origin': 'Methane has been present in Earth\'s atmosphere for billions of years, produced by biological and geological processes.',
        'fun_fact': 'Methane is over 80 times more potent than CO₂ as a greenhouse gas over 20 years!'
    },
    'Si+O': {
        'formula': 'SiO₂',
        'name': 'Silicon Dioxide (Silica)',
        'definition': 'Silicon dioxide is a chemical compound that is an oxide of silicon, commonly found in nature as quartz.',
        'origin': 'Silica makes up about 59% of Earth\'s crust and has existed since the planet formed.',
        'fun_fact': 'Glass is made by melting silica sand at temperatures over 1700°C!'
    },
    'P+O': {
        'formula': 'P₄O₁₀',
        'name': 'Phosphorus Pentoxide',
        'definition': 'Phosphorus pentoxide is a powerful dehydrating agent that removes water from compounds.',
        'origin': 'Discovered in 1777 by Carl Wilhelm Scheele.',
        'fun_fact': 'P₄O₁₀ is so hygroscopic that it can extract water from air!'
    },
    'K+O': {
        'formula': 'K₂O',
        'name': 'Potassium Oxide',
        'definition': 'Potassium oxide is an ionic compound of potassium and oxygen, highly basic in nature.',
        'origin': 'Used in traditional glassmaking since ancient times.',
        'fun_fact': 'K₂O reacts so violently with water that it can ignite hydrogen gas produced!'
    },
    'Al+O': {
        'formula': 'Al₂O₃',
        'name': 'Aluminum Oxide',
        'definition': 'Aluminum oxide is a chemical compound of aluminum and oxygen, commonly known as alumina.',
        'origin': 'Natural deposits have been used since ancient times for abrasives and pigments.',
        'fun_fact': 'Al₂O₃ is the second hardest natural material after diamond!'
    },
    'Zn+O': {
        'formula': 'ZnO',
        'name': 'Zinc Oxide',
        'definition': 'Zinc oxide is an inorganic compound with the formula ZnO, a white powder that is insoluble in water.',
        'origin': 'Used in cosmetics and ointments for thousands of years.',
        'fun_fact': 'ZnO is used in sunscreen to block harmful UV rays!'
    },
    'Cu+O': {
        'formula': 'CuO',
        'name': 'Copper(II) Oxide',
        'definition': 'Copper(II) oxide is a black solid that is the oxide of copper.',
        'origin': 'Used as a pigment since ancient Egypt.',
        'fun_fact': 'CuO is used to make batteries and as a catalyst in chemical reactions!'
    },
    'Ag+O': {
        'formula': 'Ag₂O',
        'name': 'Silver(I) Oxide',
        'definition': 'Silver(I) oxide is a chemical compound of silver and oxygen, a black or dark brown solid.',
        'origin': 'Used in early photography and medicine.',
        'fun_fact': 'Ag₂O is used in silver-oxide batteries, which have higher energy density than standard batteries!'
    },
    'Au+O': {
        'formula': 'Au₂O₃',
        'name': 'Gold(III) Oxide',
        'definition': 'Gold(III) oxide is a dark brown to black solid compound of gold and oxygen.',
        'origin': 'First synthesized in 1943, gold was long thought to be unreactive.',
        'fun_fact': 'Gold can form compounds despite being called "noble" - it\'s just very selective!'
    },
    'C+H+O': {
        'formula': 'CH₂O',
        'name': 'Formaldehyde',
        'definition': 'Formaldehyde is a naturally occurring organic compound with the formula CH₂O.',
        'origin': 'Discovered in 1859 by Aleksandr Butlerov.',
        'fun_fact': 'Formaldehyde is produced in small amounts by all living organisms as part of normal metabolism!'
    },
    'N+H': {
        'formula': 'NH₃',
        'name': 'Ammonia',
        'definition': 'Ammonia is a compound of nitrogen and hydrogen with the formula NH₃, a colorless gas with a pungent smell.',
        'origin': 'First synthesized by Joseph Priestley in 1774.',
        'fun_fact': 'Ammonia is used in cleaning products and is essential for fertilizer production!'
    }
}

def check_element_combination(element1, element2):
    """Check if two elements can combine and return the compound information"""
    # Try both combinations (element1+element2 and element2+element1)
    combination1 = f"{element1}+{element2}"
    combination2 = f"{element2}+{element1}"
    
    if combination1 in ELEMENT_COMBINATIONS:
        return ELEMENT_COMBINATIONS[combination1]
    elif combination2 in ELEMENT_COMBINATIONS:
        return ELEMENT_COMBINATIONS[combination2]
    else:
        return None

def generate_multiple_choice_question(correct_atomic_number, difficulty):
    correct_element = ELEMENTS[correct_atomic_number]
    settings = get_difficulty_settings(difficulty)
    num_choices = settings['choices']
    
    # question types 
    question_types = [
        {
            'question': f"Which element has atomic number {correct_atomic_number}?",
            'answer_type': 'element_name',
            'correct_answer': correct_element['name']
        },
        {
            'question': f"What is the chemical symbol for {correct_element['name']}?",
            'answer_type': 'symbol',
            'correct_answer': correct_element['symbol']
        },
        {
            'question': f"Which element belongs to group {correct_element['group']} and period {correct_element['period']}?",
            'answer_type': 'element_name',
            'correct_answer': correct_element['name']
        },
        {
            'question': f"Which element is a {correct_element['category']}?",
            'answer_type': 'element_name',
            'correct_answer': correct_element['name']
        },
        {
            'question': f"What is the name of the element with symbol {correct_element['symbol']}?",
            'answer_type': 'element_name',
            'correct_answer': correct_element['name']
        },
        {
            'question': f"Which element is found in period {correct_element['period']} with atomic number {correct_atomic_number}?",
            'answer_type': 'element_name',
            'correct_answer': correct_element['name']
        },
        {
            'question': f"Which element has the symbol {correct_element['symbol']} and belongs to group {correct_element['group']}?",
            'answer_type': 'element_name',
            'correct_answer': correct_element['name']
        },
        {
            'question': f"What is the atomic number of {correct_element['name']}?",
            'answer_type': 'atomic_number',
            'correct_answer': str(correct_atomic_number)
        },
        {
            'question': f"In which group is {correct_element['name']} located?",
            'answer_type': 'group',
            'correct_answer': str(correct_element['group'])
        },
        {
            'question': f"In which period is {correct_element['name']} found?",
            'answer_type': 'period',
            'correct_answer': str(correct_element['period'])
        },
        {
            'question': f"What category does {correct_element['name']} belong to?",
            'answer_type': 'category',
            'correct_answer': correct_element['category']
        }
    ]
    
    # Select a random question type
    selected_question = random.choice(question_types)
    question = selected_question['question']
    answer_type = selected_question['answer_type']
    correct_answer = selected_question['correct_answer']
    
    #wrong choices
    wrong_choices = []
    
    if answer_type == 'element_name':
        atomic_numbers = list(ELEMENTS.keys())
        atomic_numbers.remove(correct_atomic_number)
        
        while len(wrong_choices) < num_choices - 1:
            wrong_atomic = random.choice(atomic_numbers)
            wrong_element = ELEMENTS[wrong_atomic]
            wrong_choices.append({
                'value': wrong_element['name'],
                'atomic_number': wrong_atomic,
                'display': wrong_element['name']
            })
            atomic_numbers.remove(wrong_atomic)
        
        all_choices = wrong_choices + [{
            'value': correct_element['name'],
            'atomic_number': correct_atomic_number,
            'display': correct_element['name']
        }]
        
    elif answer_type == 'symbol':
        atomic_numbers = list(ELEMENTS.keys())
        atomic_numbers.remove(correct_atomic_number)
        
        while len(wrong_choices) < num_choices - 1:
            wrong_atomic = random.choice(atomic_numbers)
            wrong_element = ELEMENTS[wrong_atomic]
            wrong_choices.append({
                'value': wrong_element['symbol'],
                'atomic_number': wrong_atomic,
                'display': wrong_element['symbol']
            })
            atomic_numbers.remove(wrong_atomic)
        
        all_choices = wrong_choices + [{
            'value': correct_element['symbol'],
            'atomic_number': correct_atomic_number,
            'display': correct_element['symbol']
        }]
        
    elif answer_type == 'atomic_number':
        all_numbers = list(range(1, 119))
        all_numbers.remove(correct_atomic_number)
        
        while len(wrong_choices) < num_choices - 1:
            wrong_number = random.choice(all_numbers)
            wrong_choices.append({
                'value': str(wrong_number),
                'atomic_number': wrong_number,
                'display': str(wrong_number)
            })
            all_numbers.remove(wrong_number)
        
        all_choices = wrong_choices + [{
            'value': str(correct_atomic_number),
            'atomic_number': correct_atomic_number,
            'display': str(correct_atomic_number)
        }]
        
    elif answer_type == 'group':
        all_groups = list(range(1, 19))
        all_groups.remove(correct_element['group'])
        
        while len(wrong_choices) < num_choices - 1:
            wrong_group = random.choice(all_groups)
            wrong_choices.append({
                'value': str(wrong_group),
                'atomic_number': correct_atomic_number,
                'display': f"Group {wrong_group}"
            })
            all_groups.remove(wrong_group)
        
        all_choices = wrong_choices + [{
            'value': str(correct_element['group']),
            'atomic_number': correct_atomic_number,
            'display': f"Group {correct_element['group']}"
        }]
        
    elif answer_type == 'period':
        all_periods = list(range(1, 8))
        all_periods.remove(correct_element['period'])
        
        while len(wrong_choices) < num_choices - 1:
            wrong_period = random.choice(all_periods)
            wrong_choices.append({
                'value': str(wrong_period),
                'atomic_number': correct_atomic_number,
                'display': f"Period {wrong_period}"
            })
            all_periods.remove(wrong_period)
        
        all_choices = wrong_choices + [{
            'value': str(correct_element['period']),
            'atomic_number': correct_atomic_number,
            'display': f"Period {correct_element['period']}"
        }]
        
    elif answer_type == 'category':
        all_categories = ['Nonmetal', 'Noble Gas', 'Alkali Metal', 'Alkaline Earth Metal', 
                         'Metalloid', 'Halogen', 'Transition Metal', 'Post-transition Metal',
                         'Lanthanide', 'Actinide']
        all_categories.remove(correct_element['category'])
        
        while len(wrong_choices) < num_choices - 1:
            wrong_category = random.choice(all_categories)
            wrong_choices.append({
                'value': wrong_category,
                'atomic_number': correct_atomic_number,
                'display': wrong_category
            })
            all_categories.remove(wrong_category)
        
        all_choices = wrong_choices + [{
            'value': correct_element['category'],
            'atomic_number': correct_atomic_number,
            'display': correct_element['category']
        }]
    
    # Shuffle choices
    random.shuffle(all_choices)
    
    return {
        'question': question,
        'answer_type': answer_type,
        'choices': all_choices
    }

def generate_fill_blanks_question(correct_atomic_number):
    element = ELEMENTS[correct_atomic_number]
    
    #fill-in-the-blank sentences
    templates = [
        f"The element with atomic number {correct_atomic_number} is ___.",
        f"___ is the element in group {element['group']} and period {element['period']}.",
        f"The chemical symbol for {element['name']} is ___.",
        f"___ has atomic number {correct_atomic_number} and belongs to the {element['category']} category.",
        f"The element with symbol {element['symbol']} in period {element['period']} is ___.",
        f"___ is a {element['category']} found in group {element['group']}.",
        f"The element in period {element['period']} with atomic number {correct_atomic_number} is ___.",
        f"___ has the chemical symbol {element['symbol']} and is in group {element['group']}."
    ]
    
    sentence = random.choice(templates)
    return {'sentence': sentence, 'blanks': sentence.count('___')}

def generate_true_false_question(correct_atomic_number):
    element = ELEMENTS[correct_atomic_number]
    
    statements = [
        f"{element['name']} has atomic number {correct_atomic_number}.",
        f"{element['name']} belongs to group {element['group']}.",
        f"{element['name']} is in period {element['period']}.",
        f"{element['name']} is a {element['category']}."
    ]
    
    statement = random.choice(statements)
    is_true = True

    if random.random() < 0.5:
        is_true = False
  
        if 'atomic number' in statement:
            wrong_number = random.randint(1, 118)
            while wrong_number == correct_atomic_number:
                wrong_number = random.randint(1, 118)
            statement = statement.replace(str(correct_atomic_number), str(wrong_number))
        elif 'group' in statement:
            wrong_group = random.randint(1, 18)
            while wrong_group == element['group']:
                wrong_group = random.randint(1, 18)
            statement = statement.replace(f"group {element['group']}", f"group {wrong_group}")
        elif 'period' in statement:
            wrong_period = random.randint(1, 7)
            while wrong_period == element['period']:
                wrong_period = random.randint(1, 7)
            statement = statement.replace(f"period {element['period']}", f"period {wrong_period}")
    
    return {'statement': statement, 'is_true': is_true}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/elements')
def get_elements():
    return jsonify(ELEMENTS)

@app.route('/api/new_question')
def new_question():
    game_mode = request.args.get('mode', 'periodic_table')
    difficulty = request.args.get('difficulty', 'medium')
    
    atomic_number = random.randint(1, 118)
    element = ELEMENTS[atomic_number]
    settings = get_difficulty_settings(difficulty)
    
    all_hints = [
        f"Atomic Number: {atomic_number}",
        f"Group: {element['group']}",
        f"Period: {element['period']}",
        f"Category: {element['category']}"
    ]
    
    # Select hints based on difficulty
    hints = random.sample(all_hints, min(settings['hints'], len(all_hints)))
    
    response = {
        'atomic_number': atomic_number,
        'element': element,
        'hints': hints,
        'game_mode': game_mode,
        'difficulty': difficulty,
        'total_questions': settings['questions']
    }
    
    if game_mode == 'multiple_choice':
        mc_data = generate_multiple_choice_question(atomic_number, difficulty)
        response['question'] = mc_data['question']
        response['answer_type'] = mc_data['answer_type']
        response['choices'] = mc_data['choices']
    elif game_mode == 'fill_blanks':
        response['fill_blanks'] = generate_fill_blanks_question(atomic_number)
    elif game_mode == 'true_false':
        response['true_false'] = generate_true_false_question(atomic_number)
    
    return jsonify(response)

@app.route('/api/combine_elements', methods=['POST'])
def combine_elements():
    data = request.json
    element1_symbol = data.get('element1')
    element2_symbol = data.get('element2')
    
    if not element1_symbol or not element2_symbol:
        return jsonify({
            'success': False,
            'message': 'Please select two elements to combine.'
        })
    
    if element1_symbol == element2_symbol:
        return jsonify({
            'success': False,
            'message': 'Please select two different elements.'
        })
    
    # Check if the combination exists
    compound = check_element_combination(element1_symbol, element2_symbol)
    
    if compound:
        return jsonify({
            'success': True,
            'compound': compound
        })
    else:
        return jsonify({
            'success': False,
            'message': f'{element1_symbol} and {element2_symbol} do not form a known compound in our database. Try different combinations!'
        })

@app.route('/api/check_answer', methods=['POST'])
def check_answer():
    data = request.json
    game_mode = data.get('game_mode', 'periodic_table')
    correct_atomic_number = data.get('correct_atomic_number')
    
    is_correct = False
    
    if game_mode == 'periodic_table':
        selected_atomic_number = data.get('selected_atomic_number')
        is_correct = selected_atomic_number == correct_atomic_number
    elif game_mode == 'multiple_choice':
        selected_value = data.get('selected_value')
        answer_type = data.get('answer_type')
        
        if answer_type == 'element_name':
            correct_element = ELEMENTS[correct_atomic_number]
            is_correct = selected_value == correct_element['name']
        elif answer_type == 'symbol':
            correct_element = ELEMENTS[correct_atomic_number]
            is_correct = selected_value == correct_element['symbol']
        elif answer_type == 'atomic_number':
            is_correct = selected_value == str(correct_atomic_number)
        elif answer_type == 'group':
            correct_element = ELEMENTS[correct_atomic_number]
            is_correct = selected_value == str(correct_element['group'])
        elif answer_type == 'period':
            correct_element = ELEMENTS[correct_atomic_number]
            is_correct = selected_value == str(correct_element['period'])
        elif answer_type == 'category':
            correct_element = ELEMENTS[correct_atomic_number]
            is_correct = selected_value == correct_element['category']
        else:
            is_correct = False
    elif game_mode == 'true_false':
        user_answer = data.get('user_answer')
        true_false_data = data.get('true_false_data')
        is_correct = user_answer == true_false_data['is_true']
    elif game_mode == 'fill_blanks':
        user_answer = data.get('user_answer', '').strip().lower()
        correct_element = ELEMENTS[correct_atomic_number]
        correct_symbol = correct_element['symbol'].lower()
        correct_name = correct_element['name'].lower()
        is_correct = user_answer == correct_symbol or user_answer == correct_name
    
    return jsonify({
        'is_correct': is_correct,
        'correct_element': ELEMENTS[correct_atomic_number] if not is_correct else None
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

# For Vercel deployment
from vercel_wsgi import app as handler
