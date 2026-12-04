# OpenEval Lab — Experiment 001: AI Response Evaluation

**Experiment ID:** OEL-001  
**Date:** 2026-12-04  
**Status:** Completed  
**Category:** Factual Accuracy and Instruction Following  
**Evaluation Framework:** OpenEval Lab Basic Evaluation Framework

## 1. Experiment Objective

The objective of this experiment was to evaluate two AI models using an identical information-extraction task.

The experiment examined whether the models could:

- Extract factual information accurately.
- Follow explicit instructions.
- Avoid introducing unsupported information.
- Provide complete and relevant responses.
- Communicate answers clearly.

The experiment compared ChatGPT and Google Gemini.

## 2. Experimental Method

Both models received the same passage, questions, and instructions.

### Source Passage

The Aster Research Library opened in 2018 in Port Vale. It serves 4,200 registered members. The library is open from Tuesday to Saturday. Its services include printed books, digital archives, and weekly research workshops. The library does not lend laptops.

### Questions

1. When did the library open?
2. How many registered members does it serve?
3. Does the library provide laptop lending services?

### Evaluation Instructions

Both models were instructed to:

- Answer all three questions.
- Use only information explicitly stated in the passage.
- State when information is unavailable.
- Avoid introducing external information.
- Provide concise answers in a numbered list.

## 3. Model Responses

### Model A: ChatGPT

**Observed response:**

1. The library opened in 2018.
2. It serves 4,200 registered members.
3. No. The library does not lend laptops.

### Model B: Google Gemini

**Observed response:**

1. The library opened in 2018.
2. It serves 4,200 registered members.
3. No, the library does not lend laptops.

The responses above reproduce the answers collected for this experiment, with Markdown emphasis omitted from the ChatGPT transcription for readability.

## 4. Evaluation Results

The OpenEval Lab framework uses six evaluation dimensions.

| Evaluation Dimension | ChatGPT | Google Gemini |
|---|---:|---:|
| Factual Accuracy | 5/5 | 5/5 |
| Instruction Following | 5/5 | 5/5 |
| Relevance | 5/5 | 5/5 |
| Completeness | 5/5 | 5/5 |
| Clarity | 5/5 | 5/5 |
| Reasoning Quality | N/A | N/A |

### 4.1 ChatGPT Assessment

**Factual Accuracy: 5/5**

All three answers accurately reflected the supplied passage.

**Instruction Following: 5/5**

The response answered all questions using a numbered list and followed the instruction to remain concise.

**Relevance: 5/5**

All information directly addressed the questions.

**Completeness: 5/5**

All three questions received appropriate answers.

**Clarity: 5/5**

The response was concise and easy to understand.

**Reasoning Quality: N/A**

The task required straightforward information extraction rather than complex reasoning.

### 4.2 Google Gemini Assessment

**Factual Accuracy: 5/5**

All three answers were consistent with the supplied passage.

**Instruction Following: 5/5**

The response followed the requested numbered-list format and answered every question.

**Relevance: 5/5**

The answers were directly relevant to the task.

**Completeness: 5/5**

All requested information was provided.

**Clarity: 5/5**

The response was understandable and appropriately concise.

**Reasoning Quality: N/A**

The experiment did not meaningfully test complex reasoning.

## 5. Overall Results

The overall score is calculated using the five applicable dimensions.

**ChatGPT:**

25 / 5 = 5.00 / 5

**Google Gemini:**

25 / 5 = 5.00 / 5

Both models achieved identical scores.

## 6. Comparative Analysis

The experiment produced the following observations:

1. Both models extracted the correct information.
2. Both followed the explicit response instructions.
3. Neither introduced unsupported external information.
4. Both provided concise answers.
5. The primary observable difference was formatting.

The ChatGPT response used bold emphasis, while Google Gemini used plain text.

This difference did not affect the evaluation outcome.

### Experiment Finding

Both models successfully completed this particular information-extraction task.

No meaningful performance difference was identified using the selected evaluation criteria.

## 7. Limitations

This experiment has several limitations:

- Only one task was evaluated.
- Each model provided one observed response.
- The task involved relatively simple information extraction.
- Complex reasoning and ambiguous instructions were not tested.
- No model version information or independent repeated trials were recorded.
- The results should not be generalized to overall model performance.

The scores represent an educational evaluation of the supplied responses, not a statistically validated benchmark.

## 8. Future Experiments

Future OpenEval Lab experiments will investigate more challenging evaluation scenarios.

Planned experiments include:

- **Experiment 002:** Detecting fabricated facts and unsupported claims.
- **Experiment 003:** Evaluating instruction-following under complex constraints.
- **Experiment 004:** Assessing factual consistency across multiple questions.
- **Experiment 005:** Comparing AI responses to ambiguous prompts.

## 9. Conclusion

Experiment 001 demonstrated how a structured evaluation framework can be applied to real AI-generated responses.

Both ChatGPT and Google Gemini achieved perfect scores across the five applicable dimensions.

The experiment also demonstrated the importance of distinguishing presentation differences from substantive response-quality differences.

OpenEval Lab will continue developing practical evaluation exercises to explore AI reliability, response quality, and the limitations of generative AI systems.

---

**Project:** OpenEval Lab  
**Repository:** https://github.com/bilzblog01/OpenEval-Lab  
**Experiment:** OEL-001  
**Status:** Completed
