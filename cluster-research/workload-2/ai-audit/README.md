# MIST Site 03
## Workload 2C — The Case of the Suspiciously Confident Computer

**Investigation time: approximately 45 minutes**
**THIS IS NOT A RACE.**

JINKIES! MIST Control has recovered a 2021 report describing an
artificial intelligence system that classified radio observations.

The report sounds very confident about its performance.

Your mission is to investigate whether the historical evidence
supports its claims, examine prediction reliability and compare
a small number of reproducible machine-learning experiments.

Use this README alongside your printed investigation briefing.
The briefing explains the mystery; this README provides the commands.

You do not need to run every possible experiment.

---

## 1. Get Started — The 2021 Evidence (3 minutes)

Start in the student experiment directory:

    cd /users/miststudent/research/workload-2/ai-audit/student-experiments

Set up your Python environment and results directory:

    export PYTHON=/users/miststudent/research/.venv/bin/python
    export MIST_AI_RESULTS=/users/miststudent/research/results/ai-training

Read the recovered historical report:

    cat ../historical-archive/2021-classifier-report.md

What accuracy does the report claim?

Does it explain how that figure was calculated or which
observations were included?

### Meanwhile, put the cluster to work!

MIST Control has supplied three experimental configurations:

- trial-small
- trial-medium
- trial-large

You'll use these later to investigate how model configurations
affect classification performance, prediction reliability
and computational cost.

Training takes time, so start the experiments now.

While Slurm runs the models, you can independently investigate
the recovered historical evidence.

Submit the supplied experiments:

    bash submit_array.sh experiments.txt

The submission script validates the configurations and submits
a Slurm job array.

The historical evaluation and these new experiments use
separate datasets. They answer different scientific questions.

JINKIES! There's no reason to wait for a supercomputer
when there are other clues to investigate.

---

## 2. Independent Model Audit (20 minutes)

### Does the evidence support the historical report?

The recovered evaluation records allow you to calculate
the classifier's performance independently.

Open the student Python script:

    nano audit_report.py

Find and complete the three TODO exercises:

1. Overall accuracy
   Calculate the proportion of correctly classified observations.

2. Class recall
   Calculate how many observations in each reference class
   were correctly identified.

3. Confusion matrix
   Count the reference and predicted class combinations.

   Rows represent reference classes.
   Columns represent predicted classes.

Save your changes.

Run your independent audit:

    "$PYTHON" audit_report.py

### Examine your evidence

Open the MIST Observation Viewer:

Workload 2C > 2. Independent Model Audit

Compare your generated confusion matrix with the recovered
historical confusion matrix.

Look for classification errors and differences between
the historical report and your independent calculations.

The audit also investigates how selecting observations
according to prediction confidence affects reported accuracy.

Consider:

- Does your calculated accuracy agree with the historical report?
- Which classification errors stand out?
- Can selecting observations reproduce the historical figure?
- How many observations are excluded by that selection?
- What does this change about the interpretation?

MIST CONTROL CHECKPOINT

Record your independently calculated accuracy, an important
classification error and an evidence-supported explanation
of any discrepancy.

Your objective is not to make the figures agree.

Your objective is to understand what the evidence supports.

IMPORTANT: Do not modify the recovered historical records.

---

## 3. Model Reliability (7 minutes)

### Can you trust a confident computer?

A classifier may assign a high probability to a prediction
and still be wrong.

Your Slurm experiments should now be completed or approaching
completion.

Check their status if necessary:

    squeue -u miststudent

Generate a confidence analysis using the medium configuration:

    "$PYTHON" analyse_confidence.py trial-medium

Open the MIST Observation Viewer:

Workload 2C > 3. Model Reliability

Examine one confidence or reliability chart.

Consider:

- Are high-confidence predictions always correct?
- How does observed correctness vary with confidence?
- Are some results based on relatively few observations?
- What limitations should investigators recognise?

MIST CONTROL CHECKPOINT

Record one finding supported by a chart or measurement.

Explain what prediction confidence can and cannot establish.

ZOINKS! Being confident and being correct are not the same thing.

You do not need to examine every confidence range.

---

## 4. Model Experiments (10 minutes)

### Does a bigger model mean a better model?

You submitted three supplied model configurations earlier.

Now compare two completed experiments to investigate how
model choices affect classification performance and cost.

Generate a comparison:

    "$PYTHON" compare_models.py trial-small trial-medium

Open the MIST Observation Viewer:

Workload 2C > 4. Model Experiments

Consider:

- Which model achieves better overall accuracy?
- Are all three classes handled equally well?
- What happens to RFI and TRANSIENT recall?
- How do training times compare?
- Is a more computationally demanding model necessarily better?

Use the same evaluation basis when comparing models.

MIST CONTROL CHECKPOINT

Record one meaningful model comparison.

Explain what improved, what became worse and what
additional computation was required.

One useful comparison is sufficient.

Additional configurations are optional, not required.

If a Slurm job fails, inspect its log before resubmitting.

---

## 5. Evidence Handover (5 minutes)

### RUH-ROH! MIST Control wants answers!

Prepare three concise findings for your team's final
evidence presentation.

1. HISTORICAL EVALUATION

   What did your independent audit establish about
   the historical accuracy claim, confusion matrix
   and selection of observations?

2. MODEL RELIABILITY

   What did you discover about prediction confidence
   and observed correctness?

3. MODEL EXPERIMENTS

   What did your comparison reveal about classification
   performance and computational cost?

For each finding, distinguish:

OBSERVATION
What do the records, calculations or experiments demonstrate?

INTERPRETATION
What can reasonably be inferred from those observations?

UNCERTAINTY
What remains unverified or cannot be established?

Remember:

- Historical evaluation and experimental training use
  separate datasets.
- A classifier prediction does not establish the physical
  origin of a radio signal.
- The supplied datasets are synthetic educational material.

---

## A Final Message from MIST Control

The historical report may be correct, incomplete,
misleading or simply misunderstood.

Your job is not to assume an explanation.

Your job is to investigate.

"THE COMPUTER SAID SO" IS NOT AN ACCEPTABLE FINAL EXPLANATION.

And please refrain from pulling the mask off the server.

**THIS IS NOT A RACE.**

Even meddling investigators need reproducible results.
