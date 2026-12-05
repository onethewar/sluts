<div align="center">

# BUGZ — MATHEMATICAL RESEARCH ARCHIVE

**Gⁿ · TRACE · ONCO**

### Structural mathematics, exact reconstruction and computational proof research

Founding research direction: **BUGZ** (pseudonym)  
AI-assisted mathematical derivation and implementation: **ChatGPT**

Research edition · December 4, 2026

[Mathematical results](#1-featured-mathematical-results) · [Research programs](#3-research-programs) · [Reproduction](#4-reproducibility) · [Verification](#5-evidence-and-review-standard)

</div>

---

## Research mission

This archive develops mathematical results by identifying structural invariants, deriving exact inequalities, constructing extremal examples, exposing obstructions and testing the resulting arguments computationally. Its central objective is to turn mathematical discoveries into reusable instruments for subsequent research.

The archive is a research record, not a declaration that every historical claim is correct or original. The curated results below received an AI-assisted analytic inspection; independent mathematical review, comparison with the authoritative problem statements and originality assessment remain pending.

## 1. Featured mathematical results

| Problem | Contribution | Evidence status |
|---|---|---|
| WOW II #362 | Sharp diameter inequality for trees | Complete argument candidate; historical finite checks |
| WOW II #365 | Strengthened degree-two edge inequality | Complete argument candidate; historical finite checks |
| WOW II #381 | Sharp support-neighborhood inequality extended to connected graphs | Complete argument candidate; historical finite checks |

### 1.1 — WOW II #362: Sharp diameter bound

For a finite tree of order at least three, let g denote its total domination number, c the number of components of its induced support-vertex graph, and d its diameter in edges. The manuscript establishes the candidate bound

$$d\leq 5(g-c)-1.$$

The proof partitions the tree into connected clusters associated with a minimum total dominating set. Each cluster receives a local diameter budget; contracting the clusters gives a tree whose intercluster edges can be counted exactly. The manuscript also constructs equality examples for every positive integer value of g−c.

**Significance:** a sharp structural inequality, rather than only a numerical verification of the posted radius inequality.

[Read the argument](proofs/wowii-362-365-344/proofs.txt) · [LaTeX source](proofs/wowii-362-365-344/proofs.tex) · [Checker](proofs/wowii-362-365-344/verify.py)

### 1.2 — WOW II #365: Degree-two edge bound

Let q count isolated support vertices, and m₂ count edges joining two degree-two vertices in a tree of order at least three. The proposed strengthening is

$$m_2\leq 3(g-q)-1.$$

The argument charges internal cluster edges to vertices of the total dominating set outside the isolated supports and separately counts intercluster edges.

**Significance:** a strengthened inequality obtained using the same cluster machinery as #362, illustrating the transfer of one proof instrument across multiple questions.

[Read the argument](proofs/wowii-362-365-344/proofs.txt) · [Historical results](proofs/wowii-362-365-344/results.json)

### 1.3 — WOW II #381: Support-neighborhood isolates

For a finite simple connected graph of order at least three with a leaf, let S be its support-vertex set, I the isolates of the subgraph induced by the union of open neighborhoods of S, d the maximum original-graph degree of a support vertex, and g the total domination number. The candidate theorem is

$$|I|\leq(d-1)(g-1)+1.$$

An explicit family of trees attains the bound for every pair of integers d,g≥2.

**Significance:** extends the stated tree setting to connected graphs with leaves and strengthens the inequality under the specified neighborhood convention. The curator must confirm the intended notation in the original question.

[Read the argument](proofs/wowii-381-342/proofs.txt) · [LaTeX source](proofs/wowii-381-342/proofs.tex) · [Checker](proofs/wowii-381-342/verify.py)

## 2. Historical computational evidence

These counts are reported in the manuscripts, not newly executed for this README.

| Verification population | Reported coverage |
|---|---:|
| #362/#365/#344: nonisomorphic trees, orders 3–14 | 5,445 |
| Total-domination DP versus direct subset enumeration, orders 3–11 | 434 |
| #362 extremal construction parameters | 100 |
| #381/#342: nonisomorphic trees, orders 3–12 | 985 |
| Connected graph-atlas graphs with leaves | 411 |
| #381 sharp-family parameter pairs | 81 |
| #315 prior-result controls | 16 |

All checks are reported as passing within their respective scopes. Populations may overlap; counts are not additive measures of distinct discoveries. Finite tests do not establish universal mathematical validity. The proofs must stand on their own.

The manuscripts additionally contain deductions for #342 and #344 from the established #332 bound, and a rederivation of #315. These are retained with attribution but are not counted as original featured contributions.

## 3. Research programs

The following collections are **archived research or pending review**, not additional certified discoveries.

| Program | Mathematical focus | Source |
|---|---|---|
| Graph theory | Induced paths, path covers, domination, traceability, extremal constructions | [Proof archive](proofs/) |
| Unitary perfect numbers | Prime-power support restrictions and conditional finite exclusions | [Computational certificates](computational-certificates/) |
| PARSE | Exact observation sufficiency, Boolean reconstruction, adaptive queries and instrument selection | [Individual arguments](proofs/individual/) |
| BEANSTALK | Quadratic Boolean maps, period subspaces and minimal linear factorizations | [Quadratic quotient argument](proofs/individual/beanstalk-quadratic.txt) |
| Collective compatibility | Compatibility obstructions and structured reconstruction | [Research dossier](restricted-results/collective-compatibility/) |
| Obstruction genesis | Residual-demand, matching and integrality-gap research | [Research dossier](restricted-results/obstruction-genesis/) |
| Historical frontier | Source records, ledger entries and publication provenance | [Registry](registry/) |

### Research architecture

```mermaid
flowchart TD
 A[Precise problem and assumptions] --> B[Invariant or obstruction]
 B --> C[Analytic argument]
 C --> D[Counterexample and boundary checks]
 D --> E[Reproducible computational evidence]
 E --> F[Independent review and prior art]
 F --> G[Conserved result]
 G --> B
 D -->|Failure| A
```

The diagram describes the intended research workflow, not a claim that every archive entry has passed every gate.

## 4. Reproducibility

For the two featured graph-theory packages, inspect the proof and checker before execution. Use an isolated Python environment; the manuscripts report NetworkX 3.6.1 for the first package.

```bash
git clone https://github.com/onethewar/sluts.git
cd sluts
python -m venv .venv
# Activate the environment using the command for your operating system.
python -m pip install networkx==3.6.1
python proofs/wowii-362-365-344/verify.py
python proofs/wowii-381-342/verify.py
```

These are reproduction entry points, not a fresh execution receipt. Record the exact Git commit, Python version, dependency versions, command, exit status, output and any failed assertions. Do not disable assertions. Check each script for additional requirements and output-file behavior. Historical reports may refer to artifacts not included in the repository.

## 5. Evidence and review standard

| Classification | Meaning |
|---|---|
| Analytic candidate | A complete argument is presented for a precisely stated proposition; independent validity review pending. |
| Restricted result | The stated assumptions or model delimit the claim. |
| Partial result | A necessary condition, special case or intermediate lemma; the parent problem is unresolved. |
| Conditional computation | The conclusion depends on correct exhaustive execution and completeness of the algorithm. |
| Historical record | Evidence of recorded research activity, not necessarily a valid result. |
| Independent certification | Requires an actual independent review or applicable formal proof-checking record. |

Every proposed advancement should preserve its exact assumptions, mathematical argument, dependencies, counterexamples, evidence provenance, antecedent literature and outstanding obligations. A Git commit identifies a version; it does not establish correctness, historical priority or notarization.

The [archive pull request](https://github.com/onethewar/sluts/pull/1) contains a separate [verification matrix](https://github.com/onethewar/sluts/blob/proof-archive-2026-12-03/VERIFICATION_MATRIX.md) for recovered records.

## 6. Repository navigation

```text
proofs/                     Mathematical manuscripts and historical arguments
computational-certificates/  Search implementations and recorded results
restricted-results/          Scoped mathematical research
registry/                    Historical ledgers and publication records
```

The featured index deliberately excludes unsupported claims, incomplete arguments and classical rederivations as original discoveries. Original files remain available for provenance; exclusion is not a verdict of falsity.

## 7. Attribution and review

Research direction is credited to **BUGZ**, with AI-assisted derivations and implementations credited to **ChatGPT**. Original problem authors and antecedent results must receive separate credit. In particular, the featured graph-theory manuscripts refer to Ermelinda DeLaViña and the Written on the Wall II catalogue, and to established work on total domination and support vertices by DeLaViña and collaborators.

- [Written on the Wall II — original problem catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
- [On total domination and support vertices of a tree — antecedent work](https://math1um.github.io/Research/r08.pdf)

Independent reviewers are encouraged to identify the exact statement, commit, disputed inference or dependency, and a proof, correction or counterexample. Use a repository issue or pull request to document a review.

No unrestricted Millennium Problem solution, prize award, exclusive priority, independent peer review, formal certification, commercial performance or patent entitlement is asserted. No license grant is implied by public availability. Public mathematical submissions remain withheld pending complete proof, originality and attribution review.

---

<div align="center">

**DISTINCTION → TRANSFORMATION → CONSERVATION**

**? → ! → $ → Gⁿ**

Mathematical research directed by BUGZ

</div>
