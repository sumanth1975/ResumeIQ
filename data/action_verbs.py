"""
ResumeIQ - Action Verbs Database
Comprehensive collection of action verbs for resume analysis
"""

ACTION_VERBS = {
    "leadership": [
        "led", "managed", "directed", "supervised", "coordinated",
        "orchestrated", "spearheaded", "guided", "mentored", "coached",
        "chaired", "headed", "oversaw", "presided", "commanded",
        "governed", "administered", "executed", "pioneered", "established"
    ],
    
    "achievement": [
        "achieved", "improved", "increased", "reduced", "streamlined",
        "accomplished", "attained", "completed", "delivered", "exceeded",
        "generated", "maximized", "minimized", "optimized", "outperformed",
        "surpassed", "transformed", "elevated", "strengthened", "enhanced"
    ],
    
    "innovation": [
        "created", "designed", "developed", "implemented", "launched",
        "built", "constructed", "crafted", "devised", "engineered",
        "formulated", "initiated", "invented", "conceptualized", "architected",
        "prototyped", "revolutionized", "modernized", "restructured", "reengineered"
    ],
    
    "analysis": [
        "analyzed", "evaluated", "assessed", "researched", "investigated",
        "audited", "calculated", "diagnosed", "examined", "explored",
        "forecasted", "identified", "interpreted", "measured", "modeled",
        "profiled", "quantified", "reviewed", "surveyed", "tested"
    ],
    
    "communication": [
        "presented", "negotiated", "collaborated", "facilitated", "mediated",
        "articulated", "authored", "briefed", "conveyed", "corresponded",
        "documented", "drafted", "informed", "liaised", "persuaded",
        "promoted", "publicized", "reported", "translated", "wrote"
    ],
    
    "technical": [
        "programmed", "coded", "configured", "deployed", "integrated",
        "automated", "debugged", "migrated", "optimized", "provisioned",
        "refactored", "scripted", "troubleshot", "upgraded", "virtualized",
        "compiled", "containerized", "orchestrated", "parallelized", "scaled"
    ],
    
    "financial": [
        "budgeted", "financed", "funded", "invested", "projected",
        "allocated", "audited", "balanced", "consolidated", "estimated",
        "forecasted", "monetized", "reconciled", "reduced costs", "saved"
    ],
    
    "sales_marketing": [
        "marketed", "sold", "branded", "campaigned", "converted",
        "engaged", "expanded", "launched", "positioned", "rebranded",
        "acquired", "captured", "grew", "penetrated", "retained"
    ]
}

# Flatten all action verbs into a single set for quick lookup
ALL_ACTION_VERBS = set()
for category_verbs in ACTION_VERBS.values():
    ALL_ACTION_VERBS.update(category_verbs)

# Action verb categories for display
ACTION_VERB_CATEGORIES = list(ACTION_VERBS.keys())