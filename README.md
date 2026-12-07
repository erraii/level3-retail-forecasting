# Retail demand forecasting

**LEVEL3 Data Science · Portfolio edition**

How much fresh produce will a store sell in three days? Before fitting a model, we need to know whether the store was open, whether the item was listed and which observations were available when the forecast was issued.

These five independent notebooks demonstrate selected methods from a five-week retail forecasting project. They combine project code with new, self-contained simulations. Each example runs in memory and needs no external dataset.

> **Data confidentiality**
>
> The original Kaufland data is confidential and is not included in this repository. All examples use invented records or seeded simulations. No private observations, derived tables, trained models, predictions, results, reports or screenshots are distributed.

## Explore the notebooks

| Notebook | Question | What to inspect |
| --- | --- | --- |
| [01 · Daily records](notebooks/week_1.ipynb) | When does a missing record mean zero? | Compare the eligibility flags, merge indicator and recorded quantities. |
| [02 · Segmentation](notebooks/week_2.ipynb) | Do similar sales profiles stay together? | Compare K-Means and Ward assignments, then vary the scaler and observation window. |
| [03 · Article forecasts](notebooks/week_3.ipynb) | Does a seasonal fit beat last week’s sales? | Score two baselines and a Fourier model at T+2 and T+7 on matching dates. |
| [04 · Local forecasts](notebooks/week_4.ipynb) | What can a store know three days ahead? | Inspect the training cutoff, lagged features, planned promotions and gradient boosting pipeline. |
| [05 · Input monitoring](notebooks/week_5.ipynb) | Can we distinguish a shift from a weekly pattern? | Compare a simulated change with a stable control using whole-week permutations. |

For a short walkthrough, start with Week 1, then try Weeks 4 and 5. Each notebook creates its own inputs. The examples illustrate how to test a method. Any numbers generated during execution describe only the simulation.

## Run locally

With Python 3.11 or 3.12 and [uv](https://docs.astral.sh/uv/) installed, run the following from the project root.

```bash
uv sync
uv run jupyter lab
```

Open a notebook and select **Run All Cells**. The first setup downloads dependencies. The clustering comparison fits many small models and may take longer than the other examples.

## Interpretation

- A recorded zero contributes to observed demand. A missing record affects coverage and stays missing unless its meaning is known.
- The forecast origin is the last day whose sales are available. Weeks 3 and 4 change future observations and check whether information has leaked into the forecast or its inputs.
- The aggregate and local examples retain different signed bias denominators from the project. Each notebook documents its convention. Compare methods within the same evaluation.
- A monitoring alert is a reason to investigate. It does not establish model failure or justify automatic retraining.

The wider project also covered model selection, explainability, experiment tracking, dashboarding and retraining. This edition focuses on reproducible examples and omits the full operational workflows.

## Before committing

Keep notebooks output-free. After a local run, clear all outputs and execution counts, then save. Review the source text for any sensitive content. The ignore rules allow only the listed project files. After staging, run the checks from the project root.

```bash
python tools/check_public.py
git diff --cached --stat
```

The script reads the Git index. It checks the file list, stored notebook outputs, attachments, execution metadata and common signs of credentials or machine-specific paths. It cannot determine whether a sentence or a number came from confidential data. Review all changes before committing.
