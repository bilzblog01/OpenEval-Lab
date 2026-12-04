# OpenEval Lab — Score Calculator Guide

## Overview

The OpenEval Lab Score Calculator is a beginner-friendly Python tool designed to help human evaluators calculate scores for AI-generated responses.

It uses the evaluation dimensions defined in the OpenEval Lab Basic Evaluation Framework.

## Evaluation Dimensions

The calculator supports six dimensions:

1. Factual Accuracy
2. Instruction Following
3. Relevance
4. Completeness
5. Clarity
6. Reasoning Quality

Each applicable dimension receives a score from 1 to 5.

## How to Run

You need Python 3 installed.

From the root directory of the repository, run:

```bash
python src/score_calculator.py
```

## How to Use

1. Run the program.
2. Enter a score between 1 and 5 for each applicable dimension.
3. Enter `N/A` when a dimension does not apply.
4. The program calculates the average of all applicable scores.
5. Review the final assessment.

## Scoring Interpretation

| Average Score | Assessment |
|---|---|
| 4.50–5.00 | Excellent |
| 3.50–4.49 | Good |
| 2.50–3.49 | Acceptable |
| 1.50–2.49 | Poor |
| Below 1.50 | Very Poor |

N/A entries are excluded from the average.

## Limitations

- Scores are entered manually by a human evaluator.
- The tool does not independently judge or understand AI responses.
- The scoring framework is educational and has not been scientifically validated as a universal benchmark.

## Project

OpenEval Lab is an educational project exploring AI response evaluation, reliability, and responsible assessment.

Repository: https://github.com/bilzblog01/OpenEval-Lab
