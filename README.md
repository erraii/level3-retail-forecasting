# Fresh Produce Sales Forecasting

**Eray Çakıray** · LEVEL3 Data Science

**It’s Tuesday evening. How much will a store sell on Friday?** Friday’s promotion may already be on the calendar. Wednesday’s and Thursday’s sales are still unknown. A useful three-day forecast has to respect that distinction.

During the five-week LEVEL3 Data Science track, I forecast item sales across stores and at individual locations. These five Python notebooks show how I prepared daily records, grouped stores and items, compared forecasts and monitored changes in model inputs.

> **Data confidentiality**
>
> The original Kaufland data is confidential and is not included in this repository. Each notebook generates its own synthetic data in memory. All figures below come from the simulation.

## A three-day forecast in practice

In [Week 4](notebooks/week_4.ipynb), I compare a gradient boosting model with a simple baseline for one item at one store. The baseline repeats last week’s sales for the same weekday. The model also uses recent sales trends and planned promotions.

I fit the model once, then update its inputs as new sales become available. Both methods predict the same 42 simulated days, each three days ahead.

| Forecast | WMAPE ↓ | Signed bias |
| --- | ---: | ---: |
| Same weekday last week | 41.14% | −2.04% |
| Histogram-based gradient boosting | **28.17%** | +11.39% |

**The model had lower daily errors on average. It also forecast about 111 units for every 100 sold.** A buyer relying on that forecast could end up with excess perishable stock. Before recommending the model for ordering, I would check whether the upward bias persists across more time periods.

<details>
<summary>How to reproduce and interpret the comparison</summary>

Run [Week 4](notebooks/week_4.ipynb) from top to bottom. The final table reports both metrics. WMAPE divides the sum of absolute errors by total observed sales. Signed bias divides the sum of forecast minus actual sales by the same total. Positive bias means overforecasting.

To see where the bias occurs, run this in a new cell after the final table.

```python
actual = sales.loc[test_dates]
promo = planned.loc[test_dates].map({0: "Regular", 1: "Promotion"})
error = forecast - actual

breakdown = pd.DataFrame({
    "days": actual.groupby(promo).size(),
    "bias_pct": 100 * error.groupby(promo).sum() / actual.groupby(promo).sum(),
})
display(breakdown.round(1))
```

In this run, the model overestimated sales by 13.4% on 34 regular days and 6.5% on eight promotion days. Eight promotion days provide little evidence about how well this pattern generalizes.

This run used seed 83, Python 3.12, NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0. Week 3 uses a different bias denominator, so compare bias values within each notebook.

</details>

## Notebooks

| Stage | What the notebook demonstrates |
| --- | --- |
| [01 · Daily sales records](notebooks/week_1.ipynb) | Build one row per store, item and date. Separate recorded zeros from missing sales and check whether the store was open and the item listed. |
| [02 · Store and item segmentation](notebooks/week_2.ipynb) | Compare K-Means and Ward clustering. Test whether assignments hold when the scaling method or observation window changes. |
| [03 · Aggregate forecasts](notebooks/week_3.ipynb) | Compare Fourier forecasts against two baselines for two-day and seven-day horizons. Change future sales to test for leakage. |
| [04 · Store-level forecasts](notebooks/week_4.ipynb) | Fit a scikit-learn pipeline using training data only. Verify that future sales cannot change the first test row’s features. |
| [05 · Input drift](notebooks/week_5.ipynb) | Use whole-week permutation tests and Holm correction to detect a simulated shift. Check that a stable weekly pattern raises no alert. |

The forecast target is **recorded sales**. When an item sells out, sales alone cannot tell us how many additional units customers would have bought.

## Run locally

Use Python 3.11–3.13 and [uv](https://docs.astral.sh/uv/). Run these commands from the repository root.

```bash
uv sync
uv run jupyter lab
```

Open any notebook and select **Run All Cells**. Each runs independently, so you can start with the three-day forecast in [Week 4](notebooks/week_4.ipynb).

<details>
<summary>Publication checks</summary>

Clear notebook outputs and execution counts before saving. Check the staged files before committing.

```bash
python tools/check_public.py
git diff --cached --stat
```

The [publication check](tools/check_public.py) inspects the staged file list, outputs, attachments, metadata and common credential or path patterns. Review the text and code manually for confidential details. The script does not inspect Git history.

</details>
