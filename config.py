# Default thresholds for ELECTRE methods
ELECTRE_I_THRESHOLDS = {
    'concordance': 0.75,
    'discordance': 0.25
}

ELECTRE_II_THRESHOLDS = {
    'strong_concordance': 0.75,
    'weak_concordance': 0.50,
    'strong_discordance': 0.30,
    'weak_discordance': 0.50
}

# Criteria directions
CRITERIA_DIRECTIONS = {
    'cost': 'min',
    'profitability': 'max', 
    'sustainability': 'max',
    'experience': 'max',
    'education': 'max',
    'communication': 'max'
}

# Sample data
SAMPLE_ALTERNATIVES = [
    {"name": "A1", "values": [100, 0.8, 0.9]},
    {"name": "A2", "values": [120, 0.9, 0.7]},
    {"name": "A3", "values": [110, 0.7, 0.8]}
]

SAMPLE_CRITERIA = [
    {"name": "Cost", "weight": 0.5, "direction": "min"},
    {"name": "Profitability", "weight": 0.3, "direction": "max"},
    {"name": "Sustainability", "weight": 0.2, "direction": "max"}
]