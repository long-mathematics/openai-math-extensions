# Initial audit - October 11, 2026


## Source pin

All OpenAI dependencies were checked against commit `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb` of `openai/math`, rather than against a moving `main` branch.

## Brownian sampler stabilization

Verified input: the OpenAI sampler transfers the complete reconstructed path law, not merely the terminal binary output. The manuscript now states the scope precisely: its random times measure observation-time stabilization after the path has been reconstructed and do not control spatial coding radius, finitariness, or the number of IID labels inspected.

Revisions and additions:

- replaced the potentially misleading description of the error supremum as an attained final error;
- added the full extremal Poisson point-process limit, of which the Gumbel and defect-count limits are projections;
- added a finite-dimensional Bayes comparison and the exact vector entropy--MMSE identity;
- renamed deterministic clocks to avoid collision with the finite coordinate set notation;
- pinned the OpenAI source.

## Robust random $k$-SAT variance

The frozen-coordinate calculation, potential drift for general $k$, root-flip necessity, filtration split, tower argument, and collision-moment averaging were rechecked. No mathematical defect was found in those steps.

Revisions and additions:

- separated the use of the conditional comparison ratio $b/a$, the upper incidence bound $b$, and the lower survival bound $a$;
- explained why second-moment deletion estimates do not automatically imply sub-Gaussian concentration;
- clarified that a Bernoulli-mixture decomposition does not transfer a variance lower bound;
- added an explicit lower-only counterexample with uniformly bounded hitting-time second moments;
- pinned both OpenAI SAT sources.

The matching lower bound under the full two-sided comparison remains open in this manuscript.

## Heterogeneous four-state Potts capacity

The imported statement was checked directly: the preserved class is closed under arbitrary channel parameters and nonidentical products, and the source gives the stronger fourth-moment saving used here. The manuscript now quotes that input in the exact form needed.

The local moment identities, coefficient bounds, cubic subadditivity, flow telescoping, and heterogeneous path identity were independently rechecked. The notation was separated to eliminate collisions among channel bounds, posterior vectors, flow masses, and deficits.

Proved revisions and additions:

- robust reconstruction after every fixed nonzero boundary channel;
- two-sided comparison between ordinary capacity and quadratic posterior information, linear in capacity up to truncation at one;
- an edge-local weighted necessary capacity theorem with weight $1-\lambda_e^4$ when no uniform contraction is assumed;
- an exact weighted criterion on a single ray.

A proposed full weighted converse was rejected during audit. Collapsing a cumulative-contraction stopping line creates endpoints that may share unobserved internal edge noise, so the endpoints are not conditionally independent given the block parent. The resulting object is not an ordinary Potts broadcast tree. The manuscript records this obstruction and leaves the general weighted converse open.
