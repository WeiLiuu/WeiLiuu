<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WeiLiuu/WeiLiuu/main/assets/hero-dark.svg">
  <img src="https://raw.githubusercontent.com/WeiLiuu/WeiLiuu/main/assets/hero-light.svg" width="100%" alt="Wei Liu. Machine learning engineer. Forecasting systems and open-source AI infrastructure.">
</picture>

Machine learning engineer building production forecasting and trading-decision systems for electricity spot markets. Contributor to statsmodels and torchmetrics, and active across more than 30 open-source AI projects, including Transformers, vLLM, llama.cpp and XGBoost.

机器学习工程师，负责电力现货市场价格预测与交易决策系统的研发和落地。statsmodels、torchmetrics 等开源项目贡献者，参与 Transformers、vLLM、llama.cpp、XGBoost 等三十余个 AI 开源项目，方向覆盖时序预测、大模型推理与模型评测。

### Open source

<!-- merged:start -->
Contributor to [**statsmodels**](https://github.com/statsmodels/statsmodels/pulls?q=is%3Apr%20author%3AWeiLiuu%20is%3Amerged) (3 merged PRs), [**torchmetrics**](https://github.com/Lightning-AI/torchmetrics/pull/3672) and [**Basalt**](https://github.com/jesdga95/basalt/pull/821).
<!-- merged:end -->

Also active in:

<!-- projects:start -->
- Forecasting and statistics: [XGBoost](https://github.com/dmlc/xgboost/pulls?q=is%3Apr%20author%3AWeiLiuu), [statsmodels](https://github.com/statsmodels/statsmodels/pulls?q=is%3Apr%20author%3AWeiLiuu), [Optuna](https://github.com/optuna/optuna/pulls?q=is%3Apr%20author%3AWeiLiuu), [sktime](https://github.com/sktime/sktime/pulls?q=is%3Apr%20author%3AWeiLiuu), [Darts](https://github.com/unit8co/darts/pulls?q=is%3Apr%20author%3AWeiLiuu), [neuralforecast](https://github.com/Nixtla/neuralforecast/pulls?q=is%3Apr%20author%3AWeiLiuu), [statsforecast](https://github.com/Nixtla/statsforecast/pulls?q=is%3Apr%20author%3AWeiLiuu), [MAPIE](https://github.com/scikit-learn-contrib/MAPIE/pulls?q=is%3Apr%20author%3AWeiLiuu), [arch](https://github.com/bashtage/arch/pulls?q=is%3Apr%20author%3AWeiLiuu), [utilsforecast](https://github.com/Nixtla/utilsforecast/pulls?q=is%3Apr%20author%3AWeiLiuu), [scoringrules](https://github.com/frazane/scoringrules/pulls?q=is%3Apr%20author%3AWeiLiuu), [fev](https://github.com/autogluon/fev/pulls?q=is%3Apr%20author%3AWeiLiuu)
- Evaluation and metrics: [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness/pulls?q=is%3Apr%20author%3AWeiLiuu), [OpenCompass](https://github.com/open-compass/opencompass/pulls?q=is%3Apr%20author%3AWeiLiuu), [MTEB](https://github.com/embeddings-benchmark/mteb/pulls?q=is%3Apr%20author%3AWeiLiuu), [torchmetrics](https://github.com/Lightning-AI/torchmetrics/pulls?q=is%3Apr%20author%3AWeiLiuu), [Opik](https://github.com/comet-ml/opik/pulls?q=is%3Apr%20author%3AWeiLiuu), [lighteval](https://github.com/huggingface/lighteval/pulls?q=is%3Apr%20author%3AWeiLiuu)
- LLM serving and inference: [transformers](https://github.com/huggingface/transformers/pulls?q=is%3Apr%20author%3AWeiLiuu), [llama.cpp](https://github.com/ggml-org/llama.cpp/pulls?q=is%3Apr%20author%3AWeiLiuu), [vLLM](https://github.com/vllm-project/vllm/pulls?q=is%3Apr%20author%3AWeiLiuu), [SGLang](https://github.com/sgl-project/sglang/pulls?q=is%3Apr%20author%3AWeiLiuu), [TileLang](https://github.com/tile-ai/tilelang/pulls?q=is%3Apr%20author%3AWeiLiuu), [Basalt](https://github.com/jesdga95/basalt/pulls?q=is%3Apr%20author%3AWeiLiuu)
- Training, data and agents: [LlamaIndex](https://github.com/run-llama/llama_index/pulls?q=is%3Apr%20author%3AWeiLiuu), [LlamaFactory](https://github.com/hiyouga/LlamaFactory/pulls?q=is%3Apr%20author%3AWeiLiuu), [DSPy](https://github.com/stanfordnlp/dspy/pulls?q=is%3Apr%20author%3AWeiLiuu), [datasets](https://github.com/huggingface/datasets/pulls?q=is%3Apr%20author%3AWeiLiuu), [sentence-transformers](https://github.com/huggingface/sentence-transformers/pulls?q=is%3Apr%20author%3AWeiLiuu), [Pydantic AI](https://github.com/pydantic/pydantic-ai/pulls?q=is%3Apr%20author%3AWeiLiuu), [Google ADK](https://github.com/google/adk-python/pulls?q=is%3Apr%20author%3AWeiLiuu), [AReaL](https://github.com/areal-project/AReaL/pulls?q=is%3Apr%20author%3AWeiLiuu), [prime-rl](https://github.com/PrimeIntellect-ai/prime-rl/pulls?q=is%3Apr%20author%3AWeiLiuu)
<!-- projects:end -->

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
