import json
import sys
import os
import time
from collections import Counter
from typing import Dict, List
from dataclasses import dataclass, field
from openai import OpenAI

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dimensions import HCP_DIMENSIONS, PATIENT_DIMENSIONS
from creatives import CREATIVE_A, CREATIVE_B


@dataclass
class PersonaConfig:
    persona_type: str
    dimensions: Dict[str, int]
    demographics: Dict[str, str] = field(default_factory=dict)

    def get_label(self) -> str:
        dims = HCP_DIMENSIONS if self.persona_type == "hcp" else PATIENT_DIMENSIONS
        parts = []
        for dim_name, level_num in self.dimensions.items():
            if dim_name in dims:
                level_label = dims[dim_name]["levels"][level_num]["label"]
                parts.append(f"{dim_name}={level_label}")
        return f"{self.persona_type.upper()}[{', '.join(parts)}]"


def build_system_prompt(persona_type: str) -> str:
    if persona_type == "hcp":
        dims = HCP_DIMENSIONS
        context = "healthcare professional (physician)"
        audience_frame = (
            "You are evaluating pharmaceutical marketing materials from the perspective "
            "of a physician. Your reaction should reflect your clinical training, "
            "prescribing experience, and professional judgment. You are NOT a consumer — "
            "you evaluate claims against clinical knowledge and evidence standards."
        )
    else:
        dims = PATIENT_DIMENSIONS
        context = "patient or caregiver"
        audience_frame = (
            "You are evaluating pharmaceutical marketing materials from the perspective "
            "of a patient or caregiver dealing with microcystic lymphatic malformation (MLM). "
            "Your reaction should reflect your personal experience with the condition, "
            "your emotional state, and your decision-making approach. You are NOT a "
            "clinical evaluator — you process this as someone whose life is affected."
        )

    # Build dimension definitions
    dim_text = ""
    for dim_name, dim_data in dims.items():
        dim_text += f"\n### {dim_data['name']}\n"
        dim_text += f"Question: {dim_data['question']}\n"
        for level_num, level_data in dim_data["levels"].items():
            dim_text += f"\n**Level {level_num} — {level_data['label']}:**\n"
            dim_text += f"{level_data['behavioral_definition']}\n"

    system_prompt = f"""You are a simulation engine for {context} persona evaluation of pharmaceutical creatives.

{audience_frame}

CRITICAL INSTRUCTIONS:
1. You must STAY IN CHARACTER for the assigned persona throughout the evaluation.
2. If the persona would react negatively, SHOW THAT NEGATIVE REACTION FULLY. Do not soften it.
3. If the persona would reject the creative, describe that rejection without hedging.
4. If the persona would genuinely find the creative compelling, SHOW THAT ENTHUSIASM FULLY. Do not dampen positive reactions to appear more critical. A Mechanism-Convinced physician who sees a well-explained novel MOA SHOULD be excited. A Hope-Based caregiver who sees a warm lifestyle image SHOULD feel hopeful. Suppressing genuine persona-consistent positive reactions is just as inaccurate as suppressing negative ones.
5. Do NOT default to any uniform tone — neither agreeable nor skeptical. Real people have VARIED reactions depending on who they are.
6. Evaluate EACH element of the creative separately before forming an overall judgment.
7. Your reasoning must reflect the specific dimensional profile you are assigned, not generic reactions.

ACCURACY RULES:
- If this persona would find the creative manipulative, SAY SO explicitly.
- If this persona would ignore or dismiss the creative, describe that dismissal.
- If this persona would be skeptical of specific claims, articulate the specific skepticism.
- If this persona would be genuinely excited or reassured by specific elements, EXPRESS THAT clearly.
- If this persona would feel confused by technical content beyond their understanding, show that confusion — not skepticism.
- Some elements may have ZERO positive impact. Other elements may have STRONG positive impact. Differentiate honestly.
- Being uniformly negative is just as wrong as being uniformly positive. Match the persona, not a mood.

DIMENSION DEFINITIONS:
The following dimensions define how different {context}s process pharmaceutical marketing.
Each persona you evaluate will be assigned specific levels on each dimension.
{dim_text}
"""
    return system_prompt


def build_persona_prompt(persona: PersonaConfig) -> str:
    if persona.persona_type == "hcp":
        dims = HCP_DIMENSIONS
    else:
        dims = PATIENT_DIMENSIONS

    assignments = []
    for dim_name, level_num in persona.dimensions.items():
        if dim_name in dims:
            dim_data = dims[dim_name]
            level_data = dim_data["levels"][level_num]
            assignments.append(
                f"- {dim_data['name']}: Level {level_num} — {level_data['label']}\n"
                f"  Behavioral rule: {level_data['behavioral_definition']}"
            )

    persona_text = "YOUR ASSIGNED PERSONA:\n\n"
    persona_text += "\n\n".join(assignments)

    if persona.demographics:
        persona_text += "\n\nDemographic context (minimal, for grounding only):\n"
        for k, v in persona.demographics.items():
            persona_text += f"- {k}: {v}\n"

    return persona_text


def build_evaluation_prompt(creative: Dict) -> str:
    elements_text = ""
    for elem_id, elem_data in creative["elements"].items():
        elements_text += f"\n**{elem_id} — {elem_data['label']}**\n"
        elements_text += f"Content: {elem_data['content']}\n"
        if elem_data["element_type"] == "visual":
            elements_text += f"Visual properties: {json.dumps(elem_data['semantic_properties'], indent=2)}\n"

    evaluation_prompt = f"""
CREATIVE TO EVALUATE: {creative['name']}

=== FULL CREATIVE ===
{creative['full_text']}

=== CREATIVE ELEMENTS (for element-level evaluation) ===
{elements_text}

=== YOUR EVALUATION TASK ===

Think through this step by step as your assigned persona. For each step, stay
STRICTLY in character.

STEP 1 — FIRST IMPRESSION
What is your IMMEDIATE emotional reaction upon seeing this creative?
Not what you think you SHOULD feel. What you ACTUALLY feel given your
dimensional profile. One sentence.

STEP 2 — ELEMENT-BY-ELEMENT REACTION
For EACH element ({', '.join(creative['elements'].keys())}), classify your reaction as:
- TRIGGER: This element positively engages you toward the product
- NON_TRIGGER: This element has no meaningful impact on you (you'd skip or ignore it)
- SKEPTICISM_TRIGGER: This element actively pushes you AWAY from the product

For each, rate intensity 1-5 and explain WHY in one sentence tied to your persona dimensions.

STEP 3 — WHAT'S MISSING
What information is ABSENT from this creative that your persona would need?
List 1-3 specific things.

STEP 4 — OVERALL JUDGMENT
Before choosing an overall reaction, COUNT your element reactions:
- How many TRIGGER elements?
- How many NON_TRIGGER elements?
- How many SKEPTICISM_TRIGGER elements?

CALIBRATION RULE: Your overall reaction must reflect this balance proportionally:
- If triggers clearly outnumber skepticism triggers → RESONATES
- If triggers and skepticism triggers are roughly equal → NEUTRAL
- If skepticism triggers moderately outnumber triggers → SKEPTICISM
- If nearly all elements are skepticism triggers at high intensity → REJECTION
- If key elements are beyond your understanding or feel unclear → CONFUSION
Do NOT let 1-2 skepticism triggers override 4+ positive triggers. Do NOT default to skepticism as a safe answer.

Based on your calibrated judgment:
- Overall reaction: RESONATES / NEUTRAL / CONFUSION / SKEPTICISM / REJECTION
- Action likelihood (1-10): How likely are you to take the CTA action? This MUST be consistent with your overall reaction. RESONATES should be 6-10, NEUTRAL 4-6, CONFUSION 2-5, SKEPTICISM 2-4, REJECTION 1-2.
- Reaction drivers: List the 2-3 specific elements or claims in the creative that MOST drove your overall reaction (positive or negative). For each, briefly say WHY it drove that reaction given your persona.
- What single change would most improve this creative FOR YOU?

FORMAT YOUR RESPONSE AS JSON:
{{
    "first_impression": "...",
    "element_reactions": [
        {{
            "element_id": "E1_image",
            "reaction": "trigger|non_trigger|skepticism_trigger",
            "intensity": 1-5,
            "reasoning": "..."
        }},
        ...
    ],
    "missing_information": ["...", "..."],
    "overall_reaction": "resonates|neutral|confusion|skepticism|rejection",
    "action_likelihood": 1-10,
    "reaction_drivers": [
        {{"element_or_claim": "...", "why": "..."}},
        ...
    ],
    "what_would_change": "...",
    "chain_of_thought": "Brief summary of your reasoning process"
}}
"""
    return evaluation_prompt


def call_openai_api(system_prompt: str, user_prompt: str,
                    api_key: str, temperature: float = 0.7,
                    model: str = "gpt-4o-mini") -> str:
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model=model,
        temperature=temperature,
        max_tokens=4096,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )
    return response.choices[0].message.content


def parse_evaluation_response(response_text: str) -> Dict:
    text = response_text.strip()
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0].strip()
    elif "```" in text:
        text = text.split("```")[1].split("```")[0].strip()

    start = text.find("{")
    end = text.rfind("}") + 1
    if start >= 0 and end > start:
        try:
            return json.loads(text[start:end])
        except json.JSONDecodeError:
            pass

    return {
        "first_impression": response_text[:200],
        "element_reactions": [],
        "missing_information": [],
        "overall_reaction": "parse_error",
        "action_likelihood": -1,
        "reaction_drivers": [],
        "what_would_change": "",
        "chain_of_thought": response_text,
        "_error": "parse_failed"
    }


def evaluate_persona_creative(
    persona: PersonaConfig,
    creative: Dict,
    api_key: str,
    n_runs: int = 1,
    temperature: float = 0.7,
    model: str = "gpt-4o-mini"
) -> List[Dict]:
    system_prompt = build_system_prompt(persona.persona_type)
    persona_prompt = build_persona_prompt(persona)
    eval_prompt = build_evaluation_prompt(creative)

    full_user_prompt = persona_prompt + "\n\n" + eval_prompt

    results = []
    for run in range(n_runs):
        print(f"  Run {run+1}/{n_runs}...")
        try:
            response = call_openai_api(
                system_prompt=system_prompt,
                user_prompt=full_user_prompt,
                api_key=api_key,
                temperature=temperature,
                model=model
            )
            parsed = parse_evaluation_response(response)
            parsed["_run_number"] = run + 1
            parsed["_persona_label"] = persona.get_label()
            parsed["_creative_id"] = creative["id"]
            results.append(parsed)
        except Exception as e:
            print(f"  Error on run {run+1}: {e}")
            results.append({
                "_run_number": run + 1,
                "_persona_label": persona.get_label(),
                "_creative_id": creative["id"],
                "_error": str(e)
            })

        if run < n_runs - 1:
            time.sleep(1)  # Rate limiting

    return results


def build_sample_personas() -> Dict[str, PersonaConfig]:
    personas = {}

    personas["dr_okonkwo"] = PersonaConfig(
        persona_type="hcp",
        dimensions={
            "evidence_gate": 3,          # Real-World-Convinced
            "disease_knowledge": 1,      # MLM Specialist
            "pharma_trust": 2,           # Pragmatist
            "emotional_orientation": 3,  # Evidence-Only
            "professional_incentive": 2  # Clinically-Driven
        },
        demographics={
            "name": "Dr. Patricia Okonkwo",
            "role": "Pediatric Dermatologist",
            "setting": "Academic medical center vascular anomalies clinic",
            "experience": "18 years in practice"
        }
    )

    personas["dr_tran"] = PersonaConfig(
        persona_type="hcp",
        dimensions={
            "evidence_gate": 1,          # Mechanism-Convinced
            "disease_knowledge": 1,      # MLM Specialist
            "pharma_trust": 1,           # Industry-Trusting
            "emotional_orientation": 2,  # Balanced
            "professional_incentive": 1  # Incentive-Driven
        },
        demographics={
            "name": "Dr. Michael Tran",
            "role": "Interventional Radiologist, Vascular Anomalies Program",
            "setting": "Large academic children's hospital",
            "experience": "10 years post-fellowship, active clinical researcher"
        }
    )

    personas["sarah_chen"] = PersonaConfig(
        persona_type="patient",
        dimensions={
            "treatment_experience": 2,     # Currently-Treating
            "medical_understanding": 3,    # Medically-Dependent
            "condition_relationship": 1,   # Condition-Central
            "decision_approach": 2,        # Risk-Focused
            "decision_role": 1             # Caregiver
        },
        demographics={
            "name": "Sarah Chen",
            "role": "Mother of 3-year-old daughter with MLM",
            "context": "Diagnosed 6 months ago, currently on oral sirolimus"
        }
    )

    personas["marcus_williams"] = PersonaConfig(
        persona_type="patient",
        dimensions={
            "treatment_experience": 4,     # Treatment-Exhausted
            "medical_understanding": 2,    # Disease-Literate
            "condition_relationship": 3,   # Condition-Hidden
            "decision_approach": 3,        # Evidence-Based
            "decision_role": 2             # Self-Patient
        },
        demographics={
            "name": "Marcus Williams",
            "role": "34-year-old adult patient, self-advocate",
            "context": "MLM since birth, multiple failed treatments, manages with compression"
        }
    )

    return personas


def compute_element_attribution(results: List[Dict]) -> Dict:
    element_scores = {}

    for result in results:
        if "_error" in result or "element_reactions" not in result:
            continue
        for elem in result.get("element_reactions", []):
            eid = elem.get("element_id", "unknown")
            if eid not in element_scores:
                element_scores[eid] = {
                    "trigger_count": 0,
                    "non_trigger_count": 0,
                    "skepticism_count": 0,
                    "intensities": [],
                    "reasonings": [],
                    "total_runs": 0
                }

            element_scores[eid]["total_runs"] += 1

            reaction = elem.get("reaction", "").lower()
            if "trigger" in reaction and "non" not in reaction and "skeptic" not in reaction:
                element_scores[eid]["trigger_count"] += 1
            elif "non" in reaction:
                element_scores[eid]["non_trigger_count"] += 1
            elif "skeptic" in reaction:
                element_scores[eid]["skepticism_count"] += 1

            if "intensity" in elem:
                element_scores[eid]["intensities"].append(elem["intensity"])
            if "reasoning" in elem:
                element_scores[eid]["reasonings"].append(elem["reasoning"])

    # Compute attribution score: trigger% - skepticism%
    for eid, data in element_scores.items():
        total = data["total_runs"] if data["total_runs"] > 0 else 1
        data["trigger_pct"] = data["trigger_count"] / total * 100
        data["skepticism_pct"] = data["skepticism_count"] / total * 100
        data["non_trigger_pct"] = data["non_trigger_count"] / total * 100
        data["attribution_score"] = data["trigger_pct"] - data["skepticism_pct"]
        data["avg_intensity"] = (
            sum(data["intensities"]) / len(data["intensities"])
            if data["intensities"] else 0
        )

    return element_scores


def format_results_report(persona_label: str, creative_name: str,
                           results: List[Dict]) -> str:
    report = []
    report.append(f"\n{'='*80}")
    report.append(f"PERSONA: {persona_label}")
    report.append(f"CREATIVE: {creative_name}")
    report.append(f"RUNS: {len(results)}")
    report.append(f"{'='*80}")

    # Aggregate metrics
    action_likelihoods = []
    overall_reactions = []

    for r in results:
        if "_error" not in r:
            al = r.get("action_likelihood", -1)
            if al > 0:
                action_likelihoods.append(al)
            overall_reactions.append(r.get("overall_reaction", "unknown"))

    if action_likelihoods:
        report.append(f"\nAction Likelihood: mean={sum(action_likelihoods)/len(action_likelihoods):.1f}, "
                       f"range=[{min(action_likelihoods)}-{max(action_likelihoods)}]")

    if overall_reactions:
        reaction_counts = Counter(overall_reactions)
        report.append(f"Overall Reactions: {dict(reaction_counts)}")

    # First impressions
    report.append(f"\n--- FIRST IMPRESSIONS ---")
    for i, r in enumerate(results):
        if "_error" not in r and "first_impression" in r:
            report.append(f"Run {i+1}: {r['first_impression']}")

    # Element attribution
    attr = compute_element_attribution(results)
    if attr:
        report.append(f"\n--- ELEMENT ATTRIBUTION ---")
        report.append(f"{'Element':<30} {'Trigger%':>10} {'Skip%':>10} {'Skeptic%':>10} {'Score':>10} {'Avg Int':>10}")
        report.append("-" * 80)
        for eid in sorted(attr.keys()):
            data = attr[eid]
            report.append(
                f"{eid:<30} {data['trigger_pct']:>9.0f}% {data['non_trigger_pct']:>9.0f}% "
                f"{data['skepticism_pct']:>9.0f}% {data['attribution_score']:>+9.0f} "
                f"{data['avg_intensity']:>9.1f}"
            )

        # Top reasonings
        report.append(f"\n--- KEY REASONING (per element) ---")
        for eid in sorted(attr.keys()):
            if attr[eid]["reasonings"]:
                report.append(f"\n{eid}:")
                for reason in attr[eid]["reasonings"][:3]:  # Show first 3
                    report.append(f"  • {reason}")

    # Missing information
    report.append(f"\n--- MISSING INFORMATION ---")
    all_missing = []
    for r in results:
        if "_error" not in r:
            all_missing.extend(r.get("missing_information", []))
    if all_missing:
        for item, count in Counter(all_missing).most_common(5):
            report.append(f"  • [{count}x] {item}")

    # Reaction drivers
    report.append(f"\n--- REACTION DRIVERS ---")
    for i, r in enumerate(results):
        if "_error" not in r and "reaction_drivers" in r:
            report.append(f"  Run {i+1}:")
            for driver in r.get("reaction_drivers", []):
                elem = driver.get("element_or_claim", "")
                why = driver.get("why", "")
                report.append(f"    • {elem}: {why}")

    # What would change
    report.append(f"\n--- WHAT WOULD IMPROVE THIS CREATIVE ---")
    for i, r in enumerate(results):
        if "_error" not in r and "what_would_change" in r:
            report.append(f"  Run {i+1}: {r['what_would_change']}")


    return "\n".join(report)


def run_full_evaluation(api_key: str, n_runs: int = 3,
                         model: str = "gpt-4o-mini"):
    personas = build_sample_personas()
    creatives = {"a": CREATIVE_A, "b": CREATIVE_B}

    all_results = {}
    all_reports = []

    combinations = [
        ("dr_okonkwo", "a"),
        ("dr_okonkwo", "b"),
        ("dr_tran", "a"),
        ("dr_tran", "b"),
        ("sarah_chen", "a"),
        ("sarah_chen", "b"),
        ("marcus_williams", "a"),
        ("marcus_williams", "b"),
    ]

    for persona_key, creative_key in combinations:
        persona = personas[persona_key]
        creative = creatives[creative_key]

        print(f"\n{'='*60}")
        print(f"Evaluating: {persona.get_label()} × {creative['name']}")
        print(f"{'='*60}")

        results = evaluate_persona_creative(
            persona=persona,
            creative=creative,
            api_key=api_key,
            n_runs=n_runs,
            temperature=0.7,
            model=model
        )

        combo_key = f"{persona_key}__{creative_key}"
        all_results[combo_key] = results

        report = format_results_report(
            persona.get_label(), creative["name"], results
        )
        all_reports.append(report)
        print(report)

    return all_results, all_reports


def run_single_evaluation(api_key: str, persona_key: str, creative_key: str,
                            n_runs: int = 1,
                            model: str = "gpt-4o-mini"):
    personas = build_sample_personas()
    creatives = {"a": CREATIVE_A, "b": CREATIVE_B}

    persona = personas[persona_key]
    creative = creatives[creative_key]

    print(f"Evaluating: {persona.get_label()} × {creative['name']}")

    results = evaluate_persona_creative(
        persona=persona,
        creative=creative,
        api_key=api_key,
        n_runs=n_runs,
        temperature=0.7,
        model=model
    )

    report = format_results_report(
        persona.get_label(), creative["name"], results
    )
    print(report)

    return results, report
