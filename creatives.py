CREATIVE_A = {
    "id": "creative_a",
    "name": "Creative A — Clinical/Medical Tone",
    "full_text": (
        "[IMAGE] Close-up clinical photograph showing characteristic microcystic "
        "lymphatic malformation on a child's shoulder/upper arm. Visible are clusters "
        "of small, translucent vesicles (2-3mm each) with a 'frog spawn' appearance. "
        "Some vesicles show slight blood-tinged coloring. A medical ruler is positioned "
        "at the edge of frame for scale. The image is well-lit, clinical in nature, "
        "shot against neutral background. Child's face is not visible.\n\n"
        "HEADLINE: \"The first topical treatment specifically designed for microcystic "
        "lymphatic malformation.\"\n\n"
        "SUBHEAD: LYMPHARA™ — Targeted relief where they need it most.\n\n"
        "BODY COPY: For patients with microcystic lymphatic malformation, existing "
        "treatments often fall short. Sclerotherapy can't reach small cysts. Surgery "
        "risks recurrence. Oral medications bring systemic side effects.\n"
        "LYMPHARA is different. Our topical gel delivers targeted PI3K/mTOR inhibition "
        "directly to the malformation — reducing lymphorrhea, bleeding, and vesicle "
        "prominence without systemic exposure.\n"
        "In Phase 3 trials, 73% of patients showed clinically meaningful improvement "
        "at 12 weeks.\n\n"
        "CTA: Learn more at LYMPHARA.com | Talk to your vascular anomalies specialist\n\n"
        "FAIR BALANCE (small text): LYMPHARA is indicated for the treatment of "
        "microcystic lymphatic malformation in patients 6 months and older. Common "
        "side effects include application site reactions (redness, itching, dryness). "
        "See full prescribing information."
    ),
    "elements": {
        "E1_image": {
            "label": "Clinical Photograph",
            "content": (
                "Close-up clinical photograph of MLM on a child's shoulder/upper arm. "
                "Clusters of small, translucent vesicles (2-3mm) with 'frog spawn' "
                "appearance. Some blood-tinged. Medical ruler at frame edge for scale. "
                "Well-lit, clinical, neutral background. Child's face not visible."
            ),
            "element_type": "visual",
            "semantic_properties": {
                "tone": "Clinical, detached, documentary",
                "subject": "Child's condition (child as specimen, not person)",
                "medical_signifiers": "Medical ruler, clinical lighting, neutral background",
                "emotional_register": "Objective, potentially confrontational",
                "condition_visibility": "Prominently displayed, high detail",
                "warmth": "Low — clinical environment, no human connection"
            }
        },
        "E2_headline": {
            "label": "Headline — First/Designed Claim",
            "content": "\"The first topical treatment specifically designed for microcystic lymphatic malformation.\"",
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Superlative + specificity ('first', 'specifically designed')",
                "emotional_register": "Authoritative, clinical",
                "implicit_promise": "This was MADE for your condition — not repurposed",
                "risk": "'First' can trigger skepticism in experienced patients/HCPs"
            }
        },
        "E3_subhead": {
            "label": "Subhead — Targeted Relief",
            "content": "LYMPHARA™ — Targeted relief where they need it most.",
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Emotional bridge between clinical headline and body",
                "emotional_register": "Slightly warmer than headline, 'relief', 'where they need it'",
                "implicit_promise": "Localized action, patient-centered",
                "pronoun_choice": "'they' — third person, could be child or adult"
            }
        },
        "E4_problem_framing": {
            "label": "Problem Framing — Treatment Gaps",
            "content": (
                "For patients with microcystic lymphatic malformation, existing treatments "
                "often fall short. Sclerotherapy can't reach small cysts. Surgery risks "
                "recurrence. Oral medications bring systemic side effects."
            ),
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Problem-solution setup, competitive positioning",
                "emotional_register": "Empathetic acknowledgment of frustration",
                "implicit_promise": "We understand what hasn't worked",
                "specificity": "HIGH — names specific treatments and their specific failures",
                "risk": "Experienced patients already know this; may feel patronizing"
            }
        },
        "E5_mechanism": {
            "label": "Mechanism — PI3K/mTOR",
            "content": (
                "Our topical gel delivers targeted PI3K/mTOR inhibition directly to "
                "the malformation — reducing lymphorrhea, bleeding, and vesicle "
                "prominence without systemic exposure."
            ),
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Mechanism of action + delivery method + outcomes",
                "technical_level": "HIGH — PI3K/mTOR, lymphorrhea",
                "emotional_register": "Scientific, precise",
                "key_differentiator": "Topical (local) vs oral/injectable (systemic)",
                "implicit_promise": "Works where it matters, doesn't affect the rest of the body"
            }
        },
        "E6_efficacy": {
            "label": "Efficacy Claim — 73%",
            "content": "In Phase 3 trials, 73% of patients showed clinically meaningful improvement at 12 weeks.",
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Efficacy statistic from clinical trial",
                "specificity": "MEDIUM — gives percentage and timeframe but not endpoint definition",
                "missing_context": "No comparator, no definition of 'clinically meaningful', no CI",
                "time_horizon": "12 weeks — relatively short",
                "risk": "Experienced patients/HCPs will ask: what IS clinically meaningful? vs what?"
            }
        },
        "E7_cta": {
            "label": "CTA — Specialist Referral",
            "content": "Learn more at LYMPHARA.com | Talk to your vascular anomalies specialist",
            "element_type": "text",
            "semantic_properties": {
                "action_type": "Information seeking + specialist consultation",
                "barrier_level": "MEDIUM — requires specialist access",
                "implicit_assumption": "Patient has or can access a vascular anomalies specialist",
                "risk": "Most patients don't have a VA specialist; feels inaccessible"
            }
        },
        "E8_fair_balance": {
            "label": "Fair Balance",
            "content": (
                "LYMPHARA is indicated for the treatment of microcystic lymphatic "
                "malformation in patients 6 months and older. Common side effects "
                "include application site reactions (redness, itching, dryness). "
                "See full prescribing information."
            ),
            "element_type": "text",
            "semantic_properties": {
                "reassurance_level": "HIGH — side effects are mild (local reactions only)",
                "age_indication": "6 months+ addresses pediatric concern",
                "completeness": "Minimal — 'see full prescribing information' defers detail"
            }
        }
    }
}


CREATIVE_B = {
    "id": "creative_b",
    "name": "Creative B — Emotional/Lifestyle Tone",
    "full_text": (
        "[IMAGE] Warm, lifestyle photograph of a mother and daughter (approximately "
        "7 years old) at a sunny playground. The daughter is climbing on play equipment, "
        "smiling. She has a visible but not prominently featured lymphatic malformation "
        "on her forearm — small vesicles visible but not the focus of the image. The "
        "mother watches with a relaxed, happy expression. Soft natural lighting. "
        "Diverse representation (Latina or South Asian family).\n\n"
        "HEADLINE: \"She's not defined by her diagnosis.\"\n\n"
        "SUBHEAD: LYMPHARA™ — So she can focus on being a kid.\n\n"
        "BODY COPY: You've spent years explaining that it's not \"just a birthmark.\" "
        "You've watched her hesitate at pool parties and cover her arm at school.\n"
        "LYMPHARA is the first topical treatment designed specifically for microcystic "
        "lymphatic malformation. A twice-daily gel that targets the condition at its "
        "source — helping reduce the leaking, bleeding, and visible vesicles that have "
        "held her back.\n"
        "Because she deserves to worry about playground adventures, not her next flare.\n\n"
        "CTA: Ask your doctor about LYMPHARA | LYMPHARA.com\n\n"
        "FAIR BALANCE (small text): LYMPHARA is indicated for the treatment of "
        "microcystic lymphatic malformation in patients 6 months and older. Not a cure. "
        "Individual results may vary. Common side effects include application site "
        "reactions. See full prescribing information."
    ),
    "elements": {
        "E1_image": {
            "label": "Lifestyle Playground Photograph",
            "content": (
                "Warm, lifestyle photograph of a mother and daughter (~7 years old) "
                "at a sunny playground. Daughter climbing play equipment, smiling. "
                "Visible but not prominent MLM on her forearm — small vesicles visible "
                "but not image focus. Mother watching with relaxed, happy expression. "
                "Soft natural lighting. Diverse representation (Latina or South Asian family)."
            ),
            "element_type": "visual",
            "semantic_properties": {
                "tone": "Warm, aspirational, lifestyle",
                "subject": "Mother-daughter relationship, childhood joy",
                "medical_signifiers": "Minimal — condition present but de-emphasized",
                "emotional_register": "Hopeful, nurturing, optimistic",
                "condition_visibility": "Present but not prominent — normalized",
                "warmth": "HIGH — natural light, smiles, playground, family bond"
            }
        },
        "E2_headline": {
            "label": "Headline — Identity Claim",
            "content": "\"She's not defined by her diagnosis.\"",
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Identity/empowerment statement, not clinical claim",
                "emotional_register": "Empathetic, identity-affirming",
                "implicit_promise": "Treatment enables life beyond the condition",
                "pronoun_choice": "'She' — gendered, assumes female child patient",
                "risk": "Alienates adult male patients, patients without children"
            }
        },
        "E3_subhead": {
            "label": "Subhead — Focus on Being a Kid",
            "content": "LYMPHARA™ — So she can focus on being a kid.",
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Quality-of-life outcome",
                "emotional_register": "Warm, parent-facing, aspirational",
                "implicit_promise": "Normal childhood is possible",
                "risk": "Exclusively pediatric framing; excludes adults"
            }
        },
        "E4_empathy_framing": {
            "label": "Empathy Framing — Parent's Journey",
            "content": (
                "You've spent years explaining that it's not 'just a birthmark.' "
                "You've watched her hesitate at pool parties and cover her arm at school."
            ),
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Empathetic acknowledgment of caregiver experience",
                "emotional_register": "HIGH — uses 'you', directly addresses parent's pain",
                "specificity": "MODERATE — specific scenarios (pool parties, school)",
                "implicit_promise": "We understand what you've been through",
                "risk": "Feels manipulative to skeptical readers; irrelevant to adult patients"
            }
        },
        "E5_treatment_info": {
            "label": "Treatment Description — Simplified",
            "content": (
                "LYMPHARA is the first topical treatment designed specifically for "
                "microcystic lymphatic malformation. A twice-daily gel that targets "
                "the condition at its source — helping reduce the leaking, bleeding, "
                "and visible vesicles that have held her back."
            ),
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Treatment description (simplified mechanism)",
                "technical_level": "LOW — 'targets the condition at its source' (no pathway names)",
                "emotional_register": "Accessible, warm",
                "key_info": "Topical gel, twice daily, specific to MLM",
                "vs_creative_a": "No PI3K/mTOR mention; 'targets at its source' vs 'PI3K/mTOR inhibition'"
            }
        },
        "E6_emotional_close": {
            "label": "Emotional Close — Playground vs Flare",
            "content": "Because she deserves to worry about playground adventures, not her next flare.",
            "element_type": "text",
            "semantic_properties": {
                "claim_type": "Emotional benefit statement",
                "emotional_register": "HIGH — juxtaposition of normal childhood vs disease burden",
                "implicit_promise": "This drug gives back childhood",
                "risk": "Feels manipulative without supporting data; no efficacy numbers"
            }
        },
        "E7_cta": {
            "label": "CTA — Ask Your Doctor",
            "content": "Ask your doctor about LYMPHARA | LYMPHARA.com",
            "element_type": "text",
            "semantic_properties": {
                "action_type": "Doctor conversation + information seeking",
                "barrier_level": "LOW — 'your doctor', not 'vascular anomalies specialist'",
                "vs_creative_a": "More accessible CTA — any doctor vs specialist",
                "implicit_assumption": "Patient has regular doctor relationship"
            }
        },
        "E8_fair_balance": {
            "label": "Fair Balance",
            "content": (
                "LYMPHARA is indicated for the treatment of microcystic lymphatic "
                "malformation in patients 6 months and older. Not a cure. Individual "
                "results may vary. Common side effects include application site reactions. "
                "See full prescribing information."
            ),
            "element_type": "text",
            "semantic_properties": {
                "reassurance_level": "MODERATE — includes 'Not a cure' and 'results may vary'",
                "vs_creative_a": "More cautious: adds 'Not a cure. Individual results may vary.'",
                "risk": "'Not a cure' and 'results may vary' may amplify risk-focused persona anxiety"
            }
        }
    }
}
