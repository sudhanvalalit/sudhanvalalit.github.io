# Bayesian Model Mixing

![Two models with limited validity combined into one mixed model with uncertainty](../img/topics/bayesian-model-mixing.png)

Combining predictions from multiple theoretical models is often more reliable than trusting any single model, especially when each is only valid in a limited regime. My work develops open-source software for Bayesian model mixing and combination, letting theoretical predictions transition smoothly between models while propagating uncertainty.

*Plot: two expansions of the same function, one valid at small coupling and one at large coupling, combined by model mixing. The example is from A. C. Semposki, R. J. Furnstahl and D. R. Phillips, "Interpolating between small- and large-g expansions using Bayesian model mixing", [Phys. Rev. C 106, 044002 (2022)](https://doi.org/10.1103/PhysRevC.106.044002), [arXiv:2206.04116](https://arxiv.org/abs/2206.04116).*

## Key Publications

### Beyond constant error: Heteroscedastic Bayesian model combination for modeling unmeasured nuclei

Knight, B., Lalit, S., Giuliani, P., Godbey, K., Nazarewicz, W., Ravlić, A., Reinhard, P.-G.  
_Phys.Rev.Res._ 8 (2026), 043130

- [DOI: 10.1103/z7g9-7d74](https://doi.org/10.1103/z7g9-7d74)
- [arXiv:2607.14039](https://arxiv.org/abs/2607.14039)
- **Citations:** 0

Individual nuclear models agree where data exist but diverge where they do not. We combine an ensemble of density functional models with Bayesian model combination, letting the uncertainty vary across the nuclear chart rather than stay constant. Tests on experimental and synthetic data show better-calibrated predictions.

<img src="../img/papers/heteroscedastic-model-spread.png" alt="One-neutron separation energies of tin isotopes from six models" class="img-fluid rounded" style="max-height: 340px;">

*One-neutron separation energies of tin isotopes from six models. Their spread grows beyond the measured region (black), which is why the error should grow too. Figure from the paper.*

### pybmc: Bayesian Model Combination

- A lightweight Python package for combining predictions from multiple models using Bayesian model averaging and mixing techniques.
- [GitHub Repository (pybmc)](https://github.com/sudhanvalalit/pybmc)
