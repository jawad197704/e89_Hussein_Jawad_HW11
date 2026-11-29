# Assignment 11

**Name:** Hussein Jawad

All code comes from the Lecture 11 notebooks and slides and the Lab 11 notebooks wherever they have it; each notebook starts with a "Where the code comes from" table.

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
3. For Problem 2, save the two pictures in an `images` folder inside that folder:
   - `images/cat.jpg` - from https://commons.wikimedia.org/wiki/File:Felis_catus-cat_on_snow.jpg
   - `images/sheep.jpg` - from https://commons.wikimedia.org/wiki/File:Sheep_eating_grass_edit02.jpg

   (Open the page, click the picture or "Original file", then right-click → Save image as.) If you use other pictures, update the links in Step 2 and the sentences in Step 3 of the notebook.
4. Open the notebook in Colab, **Runtime → Change runtime type → CPU** is enough, then **Runtime → Run all**. The first cell after the install mounts Google Drive (Colab asks for permission) and moves into the HW11 folder. In Problem 2 it also creates the `images` folder if it is not there yet. Problem 2 downloads the CLIP model (about 600 MB) the first time.
5. **File → Download → Download .ipynb**.

## Problems 4 and 5 - how to run them (my Windows PC, Anaconda + Ollama)

The notebooks use the models from `Lab11_RAG_with_Ollama.ipynb`: `deepseek-r1:8b` (already installed from Assignment 10, Problem 2) and `nomic-embed-text:latest`.

1. Make sure the Ollama app is running (llama icon in the system tray).
2. If `nomic-embed-text` isn't installed yet, run this in Anaconda Prompt:
   ```bash
   ollama pull nomic-embed-text
   ```
3. In Anaconda Prompt, go to the repo folder (the one with `data/`) and start Jupyter:
   ```bash
   jupyter notebook Hussein_Jawad_HW11_Problem4.ipynb
   ```
4. **Kernel → Restart Kernel and Run All Cells**. The model-check cell prints `Missing: ... run: ollama pull ...` if a model isn't installed.
5. Be patient: Problem 4 makes 8 calls to `deepseek-r1:8b` and Problem 5 makes 5. In Assignment 10 my PC (no GPU) generated about 2.3 tokens per second, so each call can take several minutes. If it is far too slow, change `CHAT_MODEL` to `"deepseek-r1:1.5b"` (and pull it).
6. Save (Ctrl+S), then do the same with `Hussein_Jawad_HW11_Problem5.ipynb`.
7. HTML versions:
   ```bash
   jupyter nbconvert --to html Hussein_Jawad_HW11_Problem4.ipynb Hussein_Jawad_HW11_Problem5.ipynb
   ```

### Troubleshooting

| Problem | Fix |
|---|---|
| `Connection refused` / `Failed to connect to Ollama` | Ollama isn't running: start the Ollama app from the Start menu |
| `Missing: nomic-embed-text:latest` or `model ... not found` | Run `ollama pull nomic-embed-text` in Anaconda Prompt |
| `expected 4 PDFs in data/*/, found 0` | Jupyter was started in another folder: start it in the repo folder that contains `data/` |
| Gradio starts on port 7861 | An earlier app is still running: run the `interface.close()` cell (Gradio is off by default anyway) |

## Running locally (all problems)

```bash
pip install -r requirements.txt
```

Keep `.env` next to the notebooks. It's in `.gitignore`, so it never gets committed.
