"""Buyer kit: deterministic engine behind the 41 "skills-para-comprar".

The skills (in .claude/skills/) tell Claude how to read documents, ask questions and write. Wherever a skill
computes a number, the computation lives here so it is reproducible and tested, following Succed's rule
"the LLM proposes, the engine scores". Every function:
- refuses to guess: missing inputs come back in `missing`, never filled with an average;
- works in the currency it is given (no conversion);
- returns `assumptions` and `warnings` next to the figures.
Thresholds: config/buyer_kit/kit_v1.yaml.
"""
from . import assessment, finance, process  # noqa: F401
