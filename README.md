<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WeiLiuu/WeiLiuu/main/assets/hero-dark.svg">
  <img src="https://raw.githubusercontent.com/WeiLiuu/WeiLiuu/main/assets/hero-light.svg" width="100%" alt="Wei Liu. Machine learning engineer. Probabilistic forecasting and evaluation correctness.">
</picture>

Machine learning engineer. I build probabilistic forecasting and trading-decision systems for electricity spot markets. My open-source work is about whether the numbers ML tools report are right: prediction intervals in forecasting libraries, and the scores and error bars that LLM evaluation harnesses produce.

机器学习工程师，做电力现货市场的概率预测与交易决策系统。开源方向是AI Infra底层架构，预测库的预测区间，以及大模型评测框架的打分和误差范围。Inspect AI、XGBoost、statsmodels、MTEB、Basalt 等项目的贡献者。

### Open source

<!-- merged:start -->
Contributor to:

- [**Inspect AI**](https://github.com/UKGovernmentBEIS/inspect_ai/pulls?q=is%3Apr%20author%3AWeiLiuu%20is%3Amerged), the UK AI Security Institute's framework for LLM evaluations
- [**XGBoost**](https://github.com/dmlc/xgboost/pulls?q=is%3Apr%20author%3AWeiLiuu%20is%3Amerged), the widely used gradient boosting library
- [**statsmodels**](https://github.com/statsmodels/statsmodels/pulls?q=is%3Apr%20author%3AWeiLiuu%20is%3Amerged), statistical models and time-series forecasting for Python
- [**MTEB**](https://github.com/embeddings-benchmark/mteb/pulls?q=is%3Apr%20author%3AWeiLiuu%20is%3Amerged), the benchmark and leaderboard for text embedding models
- [**Basalt**](https://github.com/jesdga95/basalt/pulls?q=is%3Apr%20author%3AWeiLiuu%20is%3Amerged), a local LLM inference engine for NVIDIA Blackwell GPUs

Also contributed to [AReaL](https://github.com/areal-project/AReaL/pulls?q=is%3Apr%20author%3AWeiLiuu%20is%3Amerged), [numpyro](https://github.com/pyro-ppl/numpyro/pull/2452), [scoringrules](https://github.com/frazane/scoringrules/pull/186), [neuralforecast](https://github.com/Nixtla/neuralforecast/pull/1793), [MAPIE](https://github.com/scikit-learn-contrib/MAPIE/pull/1037), [statsforecast](https://github.com/Nixtla/statsforecast/pull/1365), [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness/pull/4669), [Opik](https://github.com/comet-ml/opik/pull/9836), [arch](https://github.com/bashtage/arch/pull/1044), [linearmodels](https://github.com/bashtage/linearmodels/pull/884), [fev](https://github.com/autogluon/fev/pull/227), [sentence-transformers](https://github.com/huggingface/sentence-transformers/pull/4471), [skpro](https://github.com/sktime/skpro/pull/1272), [arviz-stats](https://github.com/arviz-devs/arviz-stats/pull/588), [aeon](https://github.com/aeon-toolkit/aeon/pull/4054) and [torchmetrics](https://github.com/Lightning-AI/torchmetrics/pull/3672).
<!-- merged:end -->

Current focus: how LLM evaluation harnesses score answers, aggregate results and report uncertainty, mostly in [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai/pulls?q=is%3Apr%20author%3AWeiLiuu) and [MTEB](https://github.com/embeddings-benchmark/mteb/pulls?q=is%3Apr%20author%3AWeiLiuu), and serving in the [Basalt](https://github.com/jesdga95/basalt/pulls?q=is%3Apr%20author%3AWeiLiuu) inference engine.

### Experience

**Machine Learning Engineer**, electricity markets

- Own the day-ahead and real-time price forecasting models for a provincial electricity spot market in China, and the strategy algorithms built on them. The models follow the market-clearing logic, so every forecast traces back to supply and demand conditions.
- Built the path from forecast to bid: probabilistic forecasts feed a price and volume optimizer with CVaR risk constraints, re-solved every few minutes and required to return an executable bid before the gate closes. The system runs in live automated trading.
- Designed and built the price forecasting system for Australia's NEM end to end: data, price and power forecasts, bidding strategy, validation and revenue estimation.
- Filed a patent on hourly dynamic ensemble forecasting, which learns per-hour model weights with multi-head self-attention and is used in forecasts for several provinces.
- Stood up the WRF weather model on an HPC cluster to supply the team's meteorological inputs.

### Background

M.S. in Electrical Engineering, Northwestern University. Earlier research on generative models (VAEs and diffusion) for imaging inverse problems.

### Contact

[WeiLiu2025.1@u.northwestern.edu](mailto:WeiLiu2025.1@u.northwestern.edu)
