# How to reproduce the V12 results

This guide lists, for each experiment in the paper (`docs/v12/paper/paper.pdf`), the command that produced it, its inputs and its outputs. The exact protocol, pass marks and dated log are in `docs/v12/experiments.md`; the short version is `docs/v12/paper/experiments.md`.

There are three levels, from cheapest to most expensive:

1. **Check the numbers** (laptop, minutes): rerun the analyses on the committed outputs in `docs/v12/results/`.
2. **Rerun the CPU parts** (laptop, hours): design models, optimiser, audit, variant building, prior-art collection.
3. **Rerun the GPU parts** (one data-centre GPU with at least 80 GB, days): every language-model and judge call.

## 1. Setup

```bash
git clone https://github.com/abhishek24024/FLBDS && cd FLBDS
uv venv --python 3.11 && uv pip install -e ".[dev]"
.venv/bin/python -m pytest -q
```

Python 3.11, with `numpy`, `scipy`, `sympy`, `pint` and `pydantic` (from `pyproject.toml`). Some analyses add packages on the fly with `uv run --no-project --with numpy …`.

GPU stages also need `vllm` and, for E1, `open_clip_torch` with `torch`. Their versions were not pinned during the runs; any 2025–2026 vLLM release that supports the models below should work, but outputs will not be byte-identical.

## 2. Models

| Role | Model (directory name on the server) | Likely Hugging Face id |
|---|---|---|
| Species recognition (E1) | `bioclip-2` | `imageomics/bioclip-2` |
| Language model, design path (E1–E4) | `Qwen3-VL-32B-Instruct-FP8` | `Qwen/Qwen3-VL-32B-Instruct-FP8` |
| E3–E4 extra models | `Qwen2.5-7B-Instruct`, `Qwen2.5-72B-Instruct-FP8` | `Qwen/Qwen2.5-7B-Instruct`, `RedHatAI/Qwen2.5-72B-Instruct-FP8-dynamic` |
| Concept generator and rewriter (E5) | `Qwen2.5-72B-Instruct-FP8` | `RedHatAI/Qwen2.5-72B-Instruct-FP8-dynamic` |
| Judges (E5, E5-R, E5-P) | `phi-4`, `Qwen3-VL-32B-Instruct-FP8`, `gpt-oss-120b` | `microsoft/phi-4`, as above, `openai/gpt-oss-120b` |
| Reference rater | Claude (Anthropic), in this assistant | model version not recorded |

**Not recorded:** model revisions (commit hashes). Record them with `huggingface-cli download <id> --revision <hash>` when you rerun.

**The reference ratings cannot be regenerated exactly.** They came from an AI assistant in conversation. To repeat them, give a fresh rater the same blinded sheet and rubric:
- `docs/v12/results/e5p_rating_sheet.csv`;
- `docs/v12/results/e5p_rating_rubric.md`.

For a human check, see `docs/v12/human_review/COORDINATOR.md`.

## 3. Level 1: check every number from committed outputs

| Paper item | Command | Output |
|---|---|---|
| E1 (§5.1) and E3–E4 (Tables 4, §5.3) | `python scripts/v12/analyse_v12_fair.py docs/v12/results OUT.json` | compare with `docs/v12/results/analysis_fair.json` |
| E5 (Table 5, §5.4) | `python scripts/v12/e5_analyse.py docs/v12/results/e5_concepts_Qwen2.5-72B-Instruct-FP8.jsonl docs/v12/results OUT.json` | compare with `docs/v12/results/e5_analysis.json` |
| E5-R (Table 6, novelty) | `uv run --no-project --with scikit-learn --with numpy python scripts/v12/r_compare.py DATA_DIR OUT.json`, with DATA_DIR holding `docs/v12/results/r3/*` plus the per-concept prior-art file (see Known gaps) | compare with `docs/v12/results/r3/r_compare.json` |
| E5-P (Table 6, physics) | `uv run --no-project --with numpy python scripts/v12/r_physics_check.py DATA_DIR OUT.json`, with DATA_DIR holding `docs/v12/results/p/r_physics_*.jsonl` and `docs/v12/results/r3/r_judge_gpt-oss-120b.jsonl` (for the old check) | compare with `docs/v12/results/p/physics_check.json` |
| 0 of 50 → 5.8% | `python -c "print(1-0.05**(1/50))"` | 0.058 |
| Thermal benchmark (§5.2) | read `docs/v10/results_72b/analysis.md` | per-condition rates and the planned tests |

Checked on 8 December 2026: the E1/E3–E4, E5 and E5-P commands above reproduce the committed JSON files exactly. Some analysis scripts expect files under the server data folder. If a path is missing, the file of the same name is in `docs/v12/results/`.

## 4. Level 2: CPU parts

| Step | Command |
|---|---|
| Design models and their tests | `.venv/bin/python -m pytest tests -q` |
| Choice-sensitive variants (E3–E4 cards) | `python scripts/v12/build_variants.py` → `flbds/v11/data/requirement_variants.json` |
| Design-model audit (S1) | `python scripts/v12/s1_audit.py OUT_DIR` |
| E1 photos | `python scripts/v12/fetch_inat_photos.py PHOTO_DIR` (iNaturalist; licences in the manifest) |
| Prior-art pool (E5) | `python scripts/v12/e5_prior_art.py POOL.json` (OpenAlex) |
| Per-concept prior art (E5) | `python scripts/v12/e5_retrieve.py CONCEPTS.jsonl POOL.json OUT.jsonl` (Crossref) |
| Wider prior art for G (E5-R) | `python scripts/v12/r_function_search.py OUT.json` (Crossref) |
| Dated inventions (E5-R) | `python scripts/v12/r_dated.py POOL.json OUT.jsonl [--heldout]` |

**OpenAlex and Crossref change over time,** so a new search returns somewhat different papers. Committed: the pre-generation pool (`docs/v12/results/e5_prior_art_pool.json`), the dated inventions and the graph method's tags for every paper (`docs/v12/results/r3/`).

## 5. Level 3: GPU parts

Each command takes the path of a downloaded model.

| Experiment | Command |
|---|---|
| E1 recognition | `python scripts/v12/e1_bioclip.py PHOTO_DIR OUT_DIR MODEL_DIR`; then `python scripts/v12/run_e1_vlm.py --model QWEN3VL --photos PHOTO_DIR --bioclip OUT_DIR/e1_bioclip.json --out OUT_DIR` and `run_e1_vlm_closed.py` with the same arguments |
| E3–E4 | `python scripts/v12/run_e3_e4_blind.py --model MODEL --out DIR --seeds 4`, once per language model. **Not** `run_e3_e4.py`, whose prompts leak the answer. |
| E5 generation | `python scripts/v12/e5_generate.py --model QWEN72B --out DIR --seeds 3` |
| E5 controls | `python scripts/v12/e5_controls.py --model QWEN72B --pool POOL.json --out DIR` |
| E5 judges | `python scripts/v12/e5_score.py --model JUDGE --concepts FILE.jsonl --out FILE.jsonl`, for phi-4 and Qwen3-VL-32B, on concepts and on controls |
| E5-R stages | `python scripts/v12/r_gpu.py STAGE --model MODEL --data DIR`; stages in the order of `scripts/v12/r_gpu_job.sh`: rewrite, judge, tag |
| E5-P physics check | `python scripts/v12/r_gpu.py physics --model JUDGE --data DIR` (see `scripts/v12/p_gpu_job.sh`) |

The `.sh` files in `scripts/v12/` are the exact job scripts used on a shared GPU server. They contain that server's paths; change `M=` and `D=` to your own folders.

Seeds:
- 3 seeds per language-model condition (4 in E3–E4);
- temperature as set in each script;
- E5-P samples 10 answers per concept at temperature 0.7.

## 6. Rebuild the paper

```bash
cd docs/v12/paper
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=paper.pdf paper.html
```

The PDF must come out at 6 A4 pages.

## Known gaps

- **No licence file yet.** Until one is added, reuse needs the author's permission.
- **Model revisions and the vLLM version were not recorded.**
- **The Claude version of the reference rater was not recorded.**
- **The per-concept prior-art file** (`e5_concepts_with_prior_art.jsonl`: each concept with its 14 papers, including third-party abstracts) and the Crossref caches are not in the repository. Rerunning `e5_retrieve.py` recreates a close but not identical version, so the judge-method (J) numbers can be checked exactly only from the committed judge outputs (`docs/v12/results/r3/r_judge_*.jsonl`).
