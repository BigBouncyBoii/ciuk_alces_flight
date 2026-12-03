# Investigation 2C: The Case of the Suspiciously Confident Computer (handout transcript)

Transcribed from the [8-page scan](../2C.pdf). The printed page labels are kept, including "AUD - 8 of 7" on the last page. The label on page 4 is cut off in the scan. Every page carries the notice "©2026 ConcertIM Limited. All rights reserved." Files on the cluster: `~/research/workload-2/ai-audit/` (copy in [cluster-research/workload-2/ai-audit/](../cluster-research/workload-2/ai-audit/)).

## AUD - 1 of 7

MIST · Moosebird Institute of Supercomputing Technology

**Investigation 2C: The Case of the Suspiciously Confident Computer**

**Time:** 35–45 minutes (maximum 60 minutes elapsed) | **Available marks:** 18

### A message from MIST Control

**WOWSERS!**

Among the materials recovered from your machine is a March 2021 report describing an experimental artificial intelligence system for classifying radio observations.

The report sounds rather pleased with the system's performance. Unfortunately, the supporting records have raised some questions.

The classifier was designed to distinguish between three types of observations:

- **BACKGROUND:** ordinary background activity.
- **RFI:** radio-frequency interference.
- **TRANSIENT:** potential transient signal events.

The system examined numerical characteristics including signal strength, repetition regularity, burst duration and frequency drift. It then assigned each observation a predicted classification and a set of probabilities.

But how reliable were those predictions? And how much confidence should investigators place in the historical report?

**Your mission:** independently examine the historical evidence, assess the classifier's reliability and conduct a small set of reproducible experiments.

Remember: **a confident computer is not necessarily a correct one.**

And please don't pull the mask off the server. We have already checked. There is no mask.

### 1. Your Investigation

You have approximately **45 minutes** for four connected investigations and a final evidence handover.

## AUD - 2 of 7

| Investigation | Time | Central question |
| --- | --- | --- |
| The 2021 Evidence | 3 min | What does the historical report claim? |
| Independent Model Audit | 20 min | Does the recovered evidence support that claim? |
| Model Reliability | 7 min | Can prediction confidence be trusted? |
| Model Experiments | 10 min | How do different configurations affect performance? |
| Evidence Board | 5 min | What can your team establish? |

You may divide the investigation between team members.

**THIS IS NOT A RACE.** Careful reasoning and reproducible evidence matter more than the number of experiments completed.

### Your starting evidence

The recovered archive contains:

- `2021-classifier-report.md`: the historical technical report.
- `evaluation-records.csv`: observation features, reference classifications, model predictions and probabilities.

The cluster also provides Python investigation scripts, synthetic model-training datasets and Slurm experiment tools.

**This printed briefing explains the investigation. For terminal commands, use the AI Investigation Quick Reference (aka README):**

```text
workload-2/ai-audit/student-experiments/README.md
```

This is the README in the **student-experiments** directory. It provides the investigation commands to get you underway.

Do not modify the recovered historical evidence.

## AUD - 3 of 7

### 2. The 2021 Evidence

#### First, examine the claim

Begin by reading the recovered March 2021 classifier report using the instructions in the **Student Investigation Quick Reference**.

The report describes a classifier that was considered sufficiently successful to support scientific interpretation of radio observations. But an impressive result is only useful if investigators understand how they obtained it.

**Look for the following:**

- What performance figure does the report claim?
- What evidence would you need to verify it?
- Does the report explain how observations were selected for evaluation?
- What limitations does the report acknowledge?

Record the reported figure before beginning your independent audit.

#### Meanwhile, put the cluster to work!

MIST Control has also recovered three experimental model configurations:

`trial-small` · `trial-medium` · `trial-large`

You'll use these later to investigate how model choices affect classification performance, prediction reliability and computational cost.

#### Understanding your experimental models

The three experimental classifiers use a machine learning technique called a **Random Forest**, implemented in Python using the **scikit-learn** machine learning library.

A Random Forest combines multiple decision trees. Each tree learns patterns from training data, using numerical characteristics of radio observations to distinguish between BACKGROUND, RFI and TRANSIENT events. The forest combines the probability estimates from its individual trees to produce a classification.

Random Forests are particularly useful for structured numerical data. They can identify complex relationships between features without requiring a large neural network or specialist GPU hardware.

However, performance depends on the quality of the training data and the model configuration. Increasing model complexity does not necessarily improve its ability to classify previously unseen observations.

## AUD - 4 of 7 (label cut off in scan)

#### Want to know more?

Visit the scikit-learn documentation at <https://scikit-learn.org> or independently research the following topics:

- Random Forest classifiers and ensemble learning
- Decision tree depth and minimum leaf samples
- Hyperparameter selection and model complexity
- Classification accuracy, recall and balanced accuracy
- Prediction confidence and probability calibration

You may also use AI assistants to help explain these concepts, understand the Python implementation and explore the differences between model configurations.

Remember to verify any explanations against the technical documentation and your own experimental evidence. Training models takes time, so there's no reason to wait until you've finished investigating the historical evidence.

**Before beginning the Independent Model Audit, use the AI Investigation Quick Reference to submit the three supplied model experiments through Slurm.**

While the cluster trains the models, you can independently audit the recovered 2021 records.

The historical evaluation and the new model experiments use separate datasets. They answer related but different questions.

**Remember:** A good investigator doesn't sit around waiting for a supercomputer when there are other clues to examine.

### 3. Independent Model Audit

#### Does the evidence support the report?

The recovered evaluation records allow you to investigate the historical claims independently.

Your Python audit contains three unfinished functions. Complete them using the instructions in the **Student Investigation Quick Reference** to calculate:

**Overall accuracy:** the proportion of evaluated observations classified correctly.

**Class recall:** the proportion of observations belonging to a particular reference class that the classifier correctly identifies.

## AUD - 5 of 7

**Confusion matrix:** a table showing how reference classifications compare with predicted classifications.

For this investigation, confusion matrix rows represent reference classes and columns represent predicted classes.

#### Investigate the results

Run your completed Python audit and open **Workload 2C → Independent Model Audit** in the MIST Observation Viewer.

Compare your confusion matrix with the recovered historical evidence.

Look carefully at classification errors, especially cases where one class is mistaken for another.

The audit also lets you investigate how selecting observations by prediction confidence changes reported accuracy and the number of observations included.

Consider:

- Does your independently calculated accuracy agree with the historical report?
- Which classification errors stand out?
- Can a selection of observations reproduce the historical figure?
- How does excluding observations affect the interpretation?
- What can you demonstrate rather than merely suspect?

#### MIST Control Checkpoint

Record your independently calculated accuracy, an important classification error and an evidence-supported explanation of any discrepancy.

Your objective is not to make the figures agree. **It is to understand what the evidence actually supports.**

### 4. Model Reliability

#### Can you trust a confident computer?

A classifier can assign a high probability to a prediction and still be wrong. Prediction confidence and observed correctness are related, but not the same.

Your Slurm experiments should now be available, or approaching completion.

## AUD - 6 of 7

Follow the **AI Investigation Quick Reference** to generate a confidence analysis for one supplied model.

Open **Workload 2C → Model Reliability** in the MIST Observation Viewer.

#### Investigate

- Do high-confidence predictions always turn out to be correct?
- How does observed correctness vary across confidence ranges?
- Are some results based on relatively few observations?
- What would make you cautious about relying on classifier probabilities?

You only need **one useful confidence analysis**, not every possible chart.

#### MIST Control Checkpoint

Record one finding supported by a chart or measurement.

Explain what the classifier's confidence can, and cannot, tell investigators.

**ZOINKS!** Being extremely confident and being correct are two very different things.

### 5. Model Experiments

#### Does a bigger model mean a better model?

You now have three supplied Random Forest configurations available for comparison. Each uses the same underlying machine learning algorithm but different **hyperparameters**, settings that control how the model learns.

| Configuration | Number of trees | Maximum tree depth | Minimum leaf samples |
| --- | --- | --- | --- |
| `trial-small` | 50 | 4 | 1 |
| `trial-medium` | 100 | 8 | 2 |
| `trial-large` | 200 | 12 | 4 |

**What do these settings mean?**

- **Number of trees:** Increasing the number of trees can improve prediction stability but generally requires more computation and memory.
- **Maximum tree depth:** Deeper trees can learn more complex relationships but may also learn patterns that are specific to the training data.

## AUD - 7 of 7

- **Minimum leaf samples:** Requiring more training observations in each final decision-tree leaf can reduce sensitivity to individual observations and noise, but may also obscure subtle patterns.

#### Why choose one configuration over another?

| Model | Potential strengths | Potential limitations |
| --- | --- | --- |
| Small | Faster training, lower resource requirements, simpler decision structures. | May struggle to capture complex relationships. |
| Medium | Designed to balance computational cost and learning capacity. | May still be unnecessarily complex or insufficiently detailed for a particular dataset. |
| Large | Greater capacity to learn complex relationships, with more trees contributing to predictions. | Higher computational cost, potential diminishing returns and risk of overfitting. |

**These are potential characteristics, not experimental findings.** Your investigation will establish how the supplied configurations actually perform.

All three models use the same training and validation datasets. Each training experiment uses one computational thread, with Slurm enabling independent experiments to run concurrently.

Because several hyperparameters change between configurations, you can compare overall performance, but you cannot attribute a performance difference to a single parameter without further controlled experiments.

Consider the scientific application as well as the computational requirements. A model that performs well overall may still be unsuitable if it fails to identify scientifically important observations.

#### MIST Control Checkpoint

Record one meaningful comparison, supported by your results. What did you gain or lose by choosing one configuration over another?

Your objective is **one defensible comparison**, not an exhaustive search for the best model. Additional experiments are optional if time remains.

### 6. Add to the Evidence Board

**RUH-ROH! MIST Control needs your findings!**

## AUD - 8 of 7

Record five things from your AI investigation:

1. **Historical accuracy:** How well the historical classifier performed against independently verified data.
2. **Classification errors:** Which classes were most frequently misclassified and why that matters.
3. **Prediction confidence:** Whether the classifier's confidence reflected its actual reliability.
4. **Model comparison:** What your experimental models revealed about accuracy, computational cost and limitations.
5. **Scientific conclusion:** What the evidence supports and what remains uncertain.

Include relevant numerical results and one or two useful plots. A short, defensible explanation is enough.

**Remember:** The historical evaluation and experimental training datasets are separate evidence sources. A classifier's prediction cannot establish the physical origin of a radio signal.

The supplied datasets are synthetic educational material.

### 7. A Final Message from MIST Control

The historical report may be correct, incomplete, misleading or simply misunderstood. Your job is not to assume an explanation. Your job is to investigate.

**"THE COMPUTER SAID SO" IS NOT AN ACCEPTABLE FINAL EXPLANATION.**

And remember:

**THIS IS NOT A RACE.**

Even meddling investigators need reproducible results.
