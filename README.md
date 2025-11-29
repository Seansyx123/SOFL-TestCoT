# SOFL-TestCoT: Formal-Specification–Guided Chain-of-Thought and Self-Testing for Reliable Code Generation

This repository provides the **official implementation and replication package** of our FM 2026 submission  
**"Formal-Specification–Guided Chain-of-Thought and Self-Testing for Reliable Code Generation"**.

It integrates **SOFL formal specifications** into the **Chain-of-Thought (CoT)** reasoning process of large language models (LLMs),  
and introduces a **self-testing (self-examination)** loop to iteratively detect and repair functional or syntactic errors,  
thereby improving the reliability and logical consistency of generated programs.

---

## 🧩 Repository Overview

```
SOFL-testCoT/
├─ env/                 # Environment and dependencies
│  └─ requirements.txt
├─ configs/             # Model configuration (OpenAI, DeepSeek, etc.)
│  └─ gpt_openai.yaml
├─ prompts/             # SOFL-CoT template and examples
│  └─ sofl_cot_template.txt
├─ datasets/            # Dataset loaders and preparation scripts
│  └─ humaneval_loader.py ...
├─ src/                 # Core source code
│  ├─ sofl_cot.py          # SOFL-CoT parsing
│  ├─ self_test.py         # Self-testing and feedback loop
│  ├─ generate.py          # Main experiment pipeline
│  ├─ eval_passk.py        # Evaluation (Pass@1)
│  └─ model_io/            # LLM interface wrappers
├─ scripts/             # Reproduction scripts
│  ├─ run_single.sh
│  ├─ run_5runs_avg.sh
│  └─ reproduce_all.sh
└─ results/             # Logs and experiment outputs
```

---

## ⚙️ Installation

```bash
git clone https://github.com/Seansyx123/SOFL-testCoT.git
cd SOFL-testCoT
pip install -r env/requirements.txt
```

To use OpenAI API models:
```bash
export OPENAI_API_KEY="YOUR_KEY"
```

---

## 🚀 Running Experiments

Run on a specific benchmark (e.g., HumanEval):

```bash
bash scripts/run_single.sh humaneval
```

Run **5 independent runs** and compute average Pass@1:

```bash
bash scripts/run_5runs_avg.sh humaneval
```

Run all benchmarks:

```bash
bash scripts/reproduce_all.sh
```

---

## 📊 Evaluation

After each run, results are saved in `results/<dataset>_seed*.jsonl`.  
To compute Pass@1:

```bash
python -m src.eval_passk results/humaneval_seed42.jsonl
```

Each experiment executes 5 independent runs (seeds 1, 11, 21, 31, 41)  
and reports the averaged Pass@1, following the procedure described in the paper.

---

## 🧠 Datasets

| Dataset | Language | Samples | Description |
|----------|-----------|----------|--------------|
| HumanEval | Python | 164 | Standard LLM code benchmark |
| MBPP | Python | 974 | Python programming problems |
| MBCPP | C++ | 848 | C++ variant for structural evaluation |
| MBPP-Java | Java | 974 | Manually translated from MBPP |
| CodeContests | Python | 1647 | contest-level programming tasks |
| SOFL-CoT Dataset | Multi | 2960 | Formal CoT prompts with SOFL reasoning |

All datasets used are publicly available via [🤗 HuggingFace](https://huggingface.co/datasets)  
and our supplementary repository: [SOFL-CoT-dataset](https://github.com/Seansyx123/SOFL-CoT-dataset).

---

## 🔄 Pipeline Description

1. **SOFL-CoT Generation**  
   The model is prompted using `prompts/sofl_cot_template.txt`, which contains both natural-language requirements and SOFL-style reasoning stubs.  
2. **Code & Test Generation**  
   The LLM generates code along with test cases derived from formal postconditions.  
3. **Self-Testing & Refinement**  
   The generated code is executed locally; if errors occur, the model receives structured feedback (stdout/stderr) and refines the code iteratively.  
4. **Evaluation**  
   Final correctness is measured using official test oracles (e.g., HumanEval, MBPP).

---

## 🧪 Example Output

```
[INFO] Task: humaneval_10
Iteration 0: failed due to SyntaxError on line 3
Iteration 1: re-generated code fixed issue.
Pass@1 = 0.845
```

---

## 🧰 Configurations

The default configuration file `configs/gpt_openai.yaml` controls the following parameters:

```yaml
temperature: 0.2
max_tokens: 1024
self_test:
  max_iters: 4
  timeout_sec: 6
```

You may modify it for other models or temperature settings.

---

## 🧾 Citation

If you use this repository, please cite:

```bibtex
@dataset{shang2025sofltestcot,
  title     = {SOFL-TestCoT: Formal-Specification–Guided Chain-of-Thought and Self-Testing for Reliable Code Generation},
  author    = {Yuxiang Shang and Shaoying Liu},
  year      = {2025},
  url       = {https://github.com/Seansyx123/SOFL-testCoT}
}
```

---

## 🧱 License

This project is released under the [MIT License](LICENSE).

---

## 🧩 Notes for Artifact Evaluation

- All scripts (`scripts/run_*.sh`) are self-contained and reproducible.
- Results can be verified by running 5 independent seeds per benchmark.
- Random seeds and temperature are fixed to ensure reproducibility.
- All execution is sandboxed using Python subprocess without external I/O.
