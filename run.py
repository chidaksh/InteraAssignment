#!/usr/bin/env python3
import sys
import os
import json
import argparse
from datetime import datetime
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pipeline import (
    run_full_evaluation, run_single_evaluation,
    build_sample_personas, evaluate_persona_creative,
    format_results_report
)
from minimal_pairs import (
    SAMPLE_MINIMAL_PAIRS, build_minimal_pair,
    compare_minimal_pair, format_comparison_report
)
from creatives import CREATIVE_A, CREATIVE_B
from dimensions import HCP_DIMENSIONS, PATIENT_DIMENSIONS

DEFAULT_MODEL = "gpt-4o-mini"


def run_minimal_pair_analysis(api_key: str, pair_name: str, creative_key: str = "a", n_runs: int = 3, model: str = DEFAULT_MODEL):
    pair_config = SAMPLE_MINIMAL_PAIRS[pair_name]
    creative = CREATIVE_A if creative_key == "a" else CREATIVE_B

    persona_a, persona_b = build_minimal_pair(
        pair_config["persona_type"],
        pair_config["base_dims"],
        pair_config["vary_dimension"],
        pair_config["level_a"],
        pair_config["level_b"]
    )

    dims = HCP_DIMENSIONS if pair_config["persona_type"] == "hcp" else PATIENT_DIMENSIONS
    dim_data = dims[pair_config["vary_dimension"]]
    label_a = dim_data["levels"][pair_config["level_a"]]["label"]
    label_b = dim_data["levels"][pair_config["level_b"]]["label"]

    print(f"\n{'='*60}")
    print(f"MINIMAL-PAIR: {pair_config['description']}")
    print(f"Varying: {pair_config['vary_dimension']}")
    print(f"  Level A: {label_a}")
    print(f"  Level B: {label_b}")
    print(f"Creative: {creative['name']}")
    print(f"{'='*60}")

    print(f"\nRunning Persona A ({label_a})...")
    results_a = evaluate_persona_creative(persona_a, creative, api_key, n_runs=n_runs, model=model)

    print(f"\nRunning Persona B ({label_b})...")
    results_b = evaluate_persona_creative(persona_b, creative, api_key, n_runs=n_runs, model=model)

    comparison = compare_minimal_pair(
        results_a, results_b,
        dim_data["name"], label_a, label_b
    )

    report = format_comparison_report(comparison)
    print(report)

    return comparison, results_a, results_b


def print_prompt_preview(persona_key: str, creative_key: str):
    from pipeline import build_system_prompt, build_persona_prompt, build_evaluation_prompt

    personas = build_sample_personas()
    creatives = {"a": CREATIVE_A, "b": CREATIVE_B}

    persona = personas[persona_key]
    creative = creatives[creative_key]

    system = build_system_prompt(persona.persona_type)
    persona_prompt = build_persona_prompt(persona)
    eval_prompt = build_evaluation_prompt(creative)

    print("=" * 80)
    print("SYSTEM PROMPT")
    print("=" * 80)
    print(system[:2000] + "\n... [truncated] ...")

    print("\n" + "=" * 80)
    print("USER PROMPT")
    print("=" * 80)
    print(persona_prompt)
    print(eval_prompt)


def main():
    parser = argparse.ArgumentParser(
        description="Persona-Creative Evaluation Pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Persona keys:  dr_okonkwo, dr_tran, sarah_chen, marcus_williams
Creative keys: a (Clinical), b (Emotional/Lifestyle)
Minimal pairs: hcp_evidence_gate, patient_treatment_experience, patient_decision_role
        """
    )
    parser.add_argument("api_key", nargs="?", default=None, help="OpenAI API key (or set OPENAI_API_KEY env var)")
    parser.add_argument("--runs", type=int, default=3, help="Runs per combination (default 3)")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--single", nargs=2, metavar=("PERSONA", "CREATIVE"), help="Run single combination")
    parser.add_argument("--minimal-pair", dest="minimal_pair", choices=list(SAMPLE_MINIMAL_PAIRS.keys()), help="Run minimal-pair analysis")
    parser.add_argument("--creative-for-pair", default="a", choices=["a", "b"], help="Which creative for minimal-pair (default: a)")
    parser.add_argument("--preview-prompt", nargs=2, metavar=("PERSONA", "CREATIVE"), help="Preview the prompt without calling API")
    parser.add_argument("--output-dir", default="./results", help="Directory for output files")

    args = parser.parse_args()

    # Preview mode (no API key needed)
    if args.preview_prompt:
        print_prompt_preview(args.preview_prompt[0], args.preview_prompt[1])
        return

    api_key = args.api_key or os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("ERROR: Provide API key as argument or set OPENAI_API_KEY env var")
        sys.exit(1)

    os.makedirs(args.output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if args.minimal_pair:
        comparison, results_a, results_b = run_minimal_pair_analysis(
            api_key, args.minimal_pair, args.creative_for_pair,
            n_runs=args.runs, model=args.model
        )
        out_file = os.path.join(args.output_dir,
                                 f"minimal_pair_{args.minimal_pair}_{timestamp}.json")
        with open(out_file, "w") as f:
            json.dump({
                "comparison": comparison,
                "results_a": results_a,
                "results_b": results_b
            }, f, indent=2, default=str)
        print(f"\nResults saved to {out_file}")

    elif args.single:
        results, report = run_single_evaluation(
            api_key, args.single[0], args.single[1],
            n_runs=args.runs, model=args.model
        )
        out_file = os.path.join(args.output_dir,
                                 f"single_{args.single[0]}_{args.single[1]}_{timestamp}.json")
        with open(out_file, "w") as f:
            json.dump({"results": results, "report": report}, f, indent=2, default=str)
        print(f"\nResults saved to {out_file}")

    else:
        results, reports = run_full_evaluation(
            api_key, n_runs=args.runs, model=args.model
        )
        out_file = os.path.join(args.output_dir, f"full_eval_{timestamp}.json")
        with open(out_file, "w") as f:
            json.dump({"results": results, "reports": reports}, f, indent=2, default=str)
        print(f"\nAll results saved to {out_file}")


if __name__ == "__main__":
    main()
