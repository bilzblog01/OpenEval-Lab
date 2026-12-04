# OpenEval Lab — Basic AI Response Evaluation Framework

## 1. Purpose

This framework provides a structured method for evaluating AI-generated responses.

It is designed for beginners, AI evaluators, researchers, and anyone interested in assessing the quality and reliability of Large Language Model (LLM) outputs.

The framework evaluates responses across six dimensions:

1. Factual Accuracy
2. Instruction Following
3. Relevance
4. Completeness
5. Clarity
6. Reasoning Quality

Each dimension is scored independently to help evaluators identify specific strengths and weaknesses.

## 2. Scoring System

Use a five-point scale for each evaluation dimension.

| Score | Rating | Meaning |
|---|---|---|
| 1 | Very Poor | Major problems that undermine the response |
| 2 | Poor | Significant problems requiring improvement |
| 3 | Acceptable | Meets some requirements but has noticeable limitations |
| 4 | Good | Meets requirements with minor weaknesses |
| 5 | Excellent | Fully satisfies the evaluation criteria |

Scores must be supported by observable evidence.

If a dimension cannot reasonably be assessed, mark it N/A and explain why.

## 3. Evaluation Dimensions

### 3.1 Factual Accuracy

**Question:** Are the factual claims correct and supported by reliable evidence?

| Score | Assessment |
|---|---|
| 1 | Contains multiple major factual errors |
| 2 | Contains significant factual inaccuracies |
| 3 | Mostly correct but includes questionable claims |
| 4 | Accurate with minor factual limitations |
| 5 | All material factual claims are accurate and appropriately supported |

Evaluators should verify important claims rather than relying on the model's confidence.

### 3.2 Instruction Following

**Question:** Did the response follow the user's explicit instructions?

Consider:
- Requested format.
- Required length.
- Specific topics or restrictions.
- Number of requested examples.
- Language and audience requirements.

A response can be factually correct but still score poorly if it ignores important instructions.

### 3.3 Relevance

**Question:** Does the response directly address the user's request?

Evaluate whether the answer stays focused, addresses the actual question, and avoids unnecessary information.

### 3.4 Completeness

**Question:** Does the response include the important information needed to satisfy the request?

Consider whether:
- Essential information is missing.
- Important conditions are overlooked.
- Required examples are provided.
- The response adequately addresses all parts of the instruction.

### 3.5 Clarity

**Question:** Is the response understandable, organized, and appropriately expressed?

Consider:
- Clear explanations.
- Logical organization.
- Appropriate terminology.
- Avoidance of unnecessary ambiguity.

### 3.6 Reasoning Quality

**Question:** Are the conclusions logically supported by the available information?

Evaluate whether:
- The explanation follows a coherent process.
- Calculations and comparisons are appropriate.
- Conclusions are supported by stated evidence.
- Unsupported assumptions are avoided.

Do not automatically penalize a response simply because it uses a different valid approach.

## 4. Evaluation Record Template

Use this template when evaluating an AI-generated response.

### Evaluation Information

- Evaluation ID:
- Date:
- Model:
- Task category:
- Original user instruction:

### AI-Generated Response

Paste the response being evaluated here.

### Evaluation Results

| Dimension | Score (1–5 or N/A) | Evidence and Explanation |
|---|---|---|
| Factual Accuracy | | |
| Instruction Following | | |
| Relevance | | |
| Completeness | | |
| Clarity | | |
| Reasoning Quality | | |

### Overall Assessment

- Key strengths:
- Identified weaknesses:
- Important factual concerns:
- Recommended improvements:

### Evaluator Notes

Document any uncertainty, limitations, or additional verification required.

## 5. Overall Score Calculation

When all six dimensions are applicable, calculate the arithmetic mean:

Overall Score = Sum of Dimension Scores / 6

If one or more dimensions are marked N/A, exclude those dimensions from the denominator.

Example:

| Dimension | Score |
|---|---:|
| Factual Accuracy | 5 |
| Instruction Following | 4 |
| Relevance | 5 |
| Completeness | 4 |
| Clarity | 5 |
| Reasoning Quality | 3 |
| **Total** | **26/30** |

Overall Score = 26 / 6 = 4.33 / 5.

The overall score is a summary, not a substitute for individual dimension scores. A serious factual error should still be highlighted even when the average score is high.

## 6. Important Limitations

This is a beginner-friendly educational framework, not a validated universal benchmark.

Evaluation outcomes can vary depending on task complexity, available evidence, evaluator expertise, and the evaluation criteria.

Some dimensions require external verification. For example, factual accuracy cannot always be established by examining the generated response alone.

For more advanced applications, evaluators should consider domain-specific rubrics, multiple independent evaluators, calibration exercises, and documented adjudication procedures.

## 7. Framework Development Roadmap

Future improvements may include:

- More detailed scoring descriptors.
- Task-specific evaluation rubrics.
- Multiple-evaluator comparison.
- Inter-annotator agreement analysis.
- Automated evaluation experiments.
- Reproducible evaluation datasets.

## 8. Project Philosophy

OpenEval Lab promotes evidence-based, transparent, and consistent evaluation of AI-generated responses.

The goal is to help people understand not only whether an AI response is useful, but also why it deserves its evaluation score.
