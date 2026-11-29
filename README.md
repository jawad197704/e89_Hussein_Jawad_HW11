# Assignment 11

**Name:** Hussein Jawad

## Files

| File | Problem |
|---|---|
| `Hussein_Jawad_HW11_Problem1.ipynb` / `.html` | Problem 1: translation with a LangChain `PromptTemplate` (variable input and output language), each translation prefixed with its language |
| `Hussein_Jawad_HW11_Problem2.ipynb` / `.html` | Problem 2: CLIP embeddings of a cat image, a sheep image and their descriptions, four cosine similarities |
| `Hussein_Jawad_HW11_Problem3.ipynb` / `.html` | Problem 3: RAG over four PDFs with LangChain, Chroma and OpenAI; finding the source of each answer |
| `Hussein_Jawad_HW11_Problem4.ipynb` / `.html` | Problem 4: the same RAG experiment with a local DeepSeek-R1 model (Ollama) |
| `Hussein_Jawad_HW11_Problem5.ipynb` / `.html` | Problem 5: DeepSeek-R1 RAG answers with the reasoning behind them |
| `data/` | the four test PDFs: `current_affairs/` (politics, sport) and `lifestyle/` (cooking, travel) |
| `make_data_pdfs.py` | the script I used to make the four PDFs (I wrote their text myself) |
| `requirements.txt` | Python packages |
| `.env.example` | template for the `.env` file with the OpenAI API key (Problems 1 and 3) |

## Problems 1, 2 and 3 - how to run them (Google Colab)

1. Put the repo folder (with `data/`) in Google Drive as `MyDrive/CSCI-E-89-1-Deep-Learning/HW11`. If it's somewhere else, change `PROJECT_DIR` in the notebooks.
2. For Problems 1 and 3, make a `.env` file in that folder (same folder as the notebooks), the same as in Assignment 10:
   ```
   OPENAI_API_KEY=sk-...
   OPENAI_KEY_NAME=e89-hw11-key
   ```
3. Open the notebook in Colab, **Runtime → Change runtime type → CPU** is enough, then **Runtime → Run all**. The Drive cell asks for permission to mount Drive.
   - Problem 2 needs no key. It downloads the CLIP model (about 600 MB) and the two pictures from Wikimedia Commons into `images/`. If a picture can't be downloaded, save it by hand as `images/cat.jpg` / `images/sheep.jpg`.
   - Problem 3 creates the Chroma database in `vectorstore_hw11/` (deleted and rebuilt on every run).
4. **File → Download → Download .ipynb**.

## Problems 4 and 5 - how to run them (my Windows PC, Anaconda + Ollama)

Ollama and DeepSeek-R1 8B are already installed from Assignment 10, Problem 2. The notebooks use the lab's model name `deepseek-r1` (= `deepseek-r1:latest`, the 8B version). If only `deepseek-r1:8b` is on the PC, the first cell pulls `deepseek-r1`; it's the same model, so this only adds the name and doesn't download 5.2 GB again.

1. Make sure the Ollama app is running (llama icon in the system tray).
2. Open **Anaconda Prompt**, go to the repo folder (the one with `data/`) and start Jupyter:
   ```bash
   jupyter notebook Hussein_Jawad_HW11_Problem4.ipynb
   ```
3. **Kernel → Restart Kernel and Run All Cells**. The notebook installs the Python packages and pulls `nomic-embed-text` (about 274 MB) if it's missing.
4. Be patient: Problem 4 makes 8 calls to `deepseek-r1` and Problem 5 makes 4. In Assignment 10 my PC (no GPU) generated about 2.3 tokens per second, so each call can take several minutes. If it is far too slow, change `CHAT_MODEL` to `"deepseek-r1:1.5b"` (and pull it).
5. Save (Ctrl+S), then do the same with `Hussein_Jawad_HW11_Problem5.ipynb`.
6. HTML versions:
   ```bash
   jupyter nbconvert --to html Hussein_Jawad_HW11_Problem4.ipynb Hussein_Jawad_HW11_Problem5.ipynb
   ```

### Troubleshooting

| Problem | Fix |
|---|---|
| `Connection refused` / `Failed to connect to Ollama` | Ollama isn't running: start the Ollama app from the Start menu |
| `model "nomic-embed-text" not found` | Run `ollama pull nomic-embed-text` in Anaconda Prompt |
| `model "deepseek-r1" not found` | Run `ollama pull deepseek-r1` in Anaconda Prompt |
| `expected 4 PDFs ... found 0` | Jupyter was started in another folder: start it in the repo folder that contains `data/` |
| Gradio starts on port 7861 | An earlier app is still running: run the `interface.close()` cell (Gradio is off by default anyway) |

## Running locally (all problems)

```bash
pip install -r requirements.txt
```

Keep `.env` next to the notebooks. It's in `.gitignore`, so it never gets committed.
