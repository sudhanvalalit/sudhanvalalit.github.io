# Emulators

![Emulated neutron star mass-radius curves matching full TOV solutions](../img/topics/emulators.png)

Emulators are fast, accurate surrogate models that replace expensive computations with machine learning-based approximations. My research develops emulation techniques for astrophysical calculations, enabling rapid parameter space exploration and Bayesian inference.

## Key Publications

### Star Log-extended eMulation: A method for efficient computation of the Tolman-Oppenheimer-Volkoff equations

Lalit, Sudhanva, Semposki, Alexandra C., Maldonado, Joshua M.  
_Phys.Rev.Res._ 7 (2025), 043037

- [DOI: 10.1103/5p3h-b8rf](https://doi.org/10.1103/5p3h-b8rf)
- [arXiv:2411.10556](https://arxiv.org/abs/2411.10556)
- [GitHub Repository (SLM)](https://github.com/asemposki/SLM)
- **Citations:** 6

Inferring the equation of state from multi-messenger data requires solving the neutron star structure equations a huge number of times. Star Log-extended eMulation (SLM) builds on Dynamic Mode Decomposition and uses the logarithmic behavior of the equations to emulate them, including tidal deformability. It reproduces high-fidelity results about 24,000 times faster for a fixed equation of state, and about 70,000 times faster for a two-parameter one.

<img src="../img/papers/star-log-emulation.png" alt="Pressure, mass and tidal-equation solutions inside neutron stars: full solutions (dotted) and SLM predictions (solid) for many central pressures" class="img-fluid rounded" style="max-height: 340px;">

*Pressure, mass and tidal-equation solutions inside neutron stars: full solutions (dotted) and SLM predictions (solid) for many central pressures. Figure from the paper.*
