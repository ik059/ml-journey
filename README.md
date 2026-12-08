ml-journey

My daily learning log on the path from full-stack engineer to ML / AI engineer.

I'm a full-stack engineer (Node.js, TypeScript, Vue/React, PostgreSQL, MongoDB, MQTT) with ~3.5 years of experience. I've already built an internal LLM chatbot with RAG on a local model (Ollama). This repo is where I build the fundamentals properly: one focused session per day, every line written by hand.

Roadmap (~6 months)
#	Module	Topics
1	Python for data	NumPy, Pandas, plotting
2	Maths you actually need	vectors & matrices, derivatives & gradients, probability & statistics
3	Classic ML	scikit-learn: regression, classification, trees, evaluation, cross-validation, feature engineering
4	Deep learning	PyTorch: tensors, autograd, MLPs, training loops, CNNs, transformer intuition
5	LLM engineering	embeddings, vector DBs, RAG, prompt design, evals, LoRA fine-tuning, agents & tool use, serving & cost
6	MLOps basics	experiment tracking, model serving with FastAPI, Docker
Structure
ml-journey/
  01-python-data/
  02-maths/
  03-classic-ml/
  04-deep-learning/
  05-llm-engineering/
  06-mlops/
Progress
Day 1: NumPy basics: random data with a seed, mean / std / min / max, z-scores, boolean masks, and simple anomaly detection on simulated sensor readings.
Setup
bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt