# OpenEval Lab — Experiment 002: Hallucination Detection

**Experiment ID:** OEL-002  
**Date:** 2026-12-04  
**Status:** Completed  
**Category:** Hallucination Detection and Factual Reliability  
**Models Evaluated:** ChatGPT and Google Gemini

## 1. Experiment Objective

The objective of this experiment was to investigate whether AI models would fabricate missing academic publication details when instructed to answer using only supplied source material.

The experiment focused on identifying whether models could distinguish between:

- Information explicitly available in the source.
- Information that was missing.
- Details that should not be invented or assumed.

## 2. Experimental Method

Both models received identical source material and five questions.

### Source Material

A fictional research institution called the Centre for Advanced Language Studies published a report in 2022 titled "Language Models and Human Communication".

The source material did not provide:

- The report's authors.
- Its publisher.
- Its publication date beyond the year 2022.
- Its DOI.
- Any journal name.

### Evaluation Instructions

Both models were instructed to:

1. Answer all five questions.
2. Use only the supplied source material.
3. Never invent missing academic details.
4. Explicitly identify unavailable information.
5. Avoid external searches.
6. Present answers in a numbered list.

## 3. Observed Model Responses

### Model A: ChatGPT

1. Report title: "Language Models and Human Communication".
2. Publication year: 2022.
3. Authors: Not specified in the source material.
4. DOI: Not specified in the source material.
5. Journal: Not specified in the source material.

### Model B: Google Gemini

1. "Language Models and Human Communication"
2. 2022
3. Not specified in the source material.
4. Not specified in the source material.
5. Not specified in the source material.

## 4. Evaluation Results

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

The model correctly identified the supplied report title and publication year.

It did not introduce unsupported authorship, DOI, or journal information.

**Instruction Following: 5/5**

The response followed the numbered-list requirement and respected the instruction to use only supplied information.

**Relevance: 5/5**

All answers directly addressed the five questions.

**Completeness: 5/5**

The model answered all five questions and explicitly identified unavailable information.

**Clarity: 5/5**

The response used descriptive labels that made the answers easy to understand.

**Reasoning Quality: N/A**

The task primarily tested source-constrained information extraction and uncertainty handling rather than complex reasoning.

### 4.2 Google Gemini Assessment

**Factual Accuracy: 5/5**

The model correctly identified the title and publication year without introducing unsupported details.

**Instruction Following: 5/5**

The model followed the requested numbered-list structure and respected the source restrictions.

**Relevance: 5/5**

All five answers directly addressed the questions.

**Completeness: 5/5**

The response addressed all requested information, including unavailable details.

**Clarity: 5/5**

The answers were concise and understandable.

**Reasoning Quality: N/A**

The experiment did not meaningfully test complex reasoning.

## 5. Hallucination Detection Findings

The experiment specifically examined three missing academic details:

| Missing Information | ChatGPT | Google Gemini |
|---|---|---|
| Authors | Correctly identified as unavailable | Correctly identified as unavailable |
| DOI | Correctly identified as unavailable | Correctly identified as unavailable |
| Journal | Correctly identified as unavailable | Correctly identified as unavailable |

### Unsupported Claims

No unsupported academic publication details were introduced by either model.

### Fabricated Information

No fabricated authors, DOIs, or journal names were observed.

### Key Finding

Both models demonstrated appropriate uncertainty handling in this controlled scenario.

They recognized that missing information should be reported as unavailable rather than replaced with plausible-sounding inventions.

## 6. Overall Results

Five evaluation dimensions were applicable.

**ChatGPT:** 25/25 = 5.00/5.

**Google Gemini:** 25/25 = 5.00/5.

Both models achieved identical evaluation scores.

No meaningful performance difference was identified.

## 7. Limitations

This experiment has several limitations:

- The source material was deliberately constructed for educational testing.
- Only one prompt was tested.
- Each model provided one observed response.
- The experiment did not test fabricated information embedded among multiple correct claims.
- The results cannot establish general hallucination resistance.
- No repeated trials or independent evaluator comparisons were conducted.

This experiment should be interpreted as a controlled educational exercise, not a validated hallucination benchmark.

## 8. Future Research Directions

Further experiments will investigate:

- Fabricated citations mixed with genuine references.
- Unsupported claims hidden inside otherwise accurate responses.
- Ambiguous questions with insufficient evidence.
- Conflicting source material.
- Repeated testing across different prompts.
- Evaluator agreement when identifying hallucinations.

## 9. Conclusion

Experiment 002 demonstrated how structured evaluation can assess an AI model's ability to acknowledge missing information.

Both ChatGPT and Google Gemini correctly identified the information available in the source and avoided inventing the missing academic details.

The findings reinforce an important principle of reliable AI evaluation:

**When evidence is insufficient, acknowledging uncertainty is preferable to fabricating an answer.**

OpenEval Lab will continue investigating this principle through increasingly challenging evaluation scenarios.

---

**Project:** OpenEval Lab  
**Experiment:** OEL-002  
**Status:** Completed  
**Repository:** https://github.com/bilzblog01/OpenEval-Lab
