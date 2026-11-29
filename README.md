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

## Problems 4 and 5 - how to run them (Google Colab with a GPU)

These use the models from `Lab11_RAG_with_Ollama.ipynb`, `deepseek-r1:8b` and `nomic-embed-text:latest`, running in Ollama on the Colab machine.

1. Use the same Drive folder as Problems 1-3 (it must contain `data/`). No `.env` is needed.
2. Open the notebook in Colab and choose **Runtime → Change runtime type → T4 GPU**.
3. **Runtime → Run all**. The notebook:
   - checks the GPU, installs the Python packages and mounts Google Drive (Colab asks for permission);
   - installs Ollama with the lab's Linux command, starts the Ollama server in the background, and pulls the two models (about 5.5 GB, a few minutes);
   - runs the RAG experiment. Problem 4 makes 8 calls to `deepseek-r1:8b` and Problem 5 makes 5.
4. **File → Download → Download .ipynb**.

Every new Colab session starts with a clean machine, so Ollama and the models are installed again each time (the set-up cells do this). If Colab disconnects in the middle, run all the cells again.

### Troubleshooting

| Problem | Fix |
|---|---|
| `nvidia-smi: command not found` or no GPU listed | The runtime has no GPU: **Runtime → Change runtime type → T4 GPU**, then run all again |
| `Ollama did not start` | Look at `/content/ollama.log` (Colab's file browser, left side) and run the cell again |
| `ollama ps` shows a large `CPU` share | The model didn't fit on the GPU (e.g. no GPU runtime); it still works, just much slower |
| `expected 4 PDFs in data/*/, found 0` | `PROJECT_DIR` doesn't point to the folder that contains `data/` |
| Gradio is off | It is off by default (`RUN_GRADIO = False`); set it to `True` to try the web page inside Colab |

To run Problems 4-5 on a PC with the Ollama app instead, skip the GPU, Drive and "Install and start Ollama" cells, and start Jupyter in the repo folder.

## Running locally (all problems)

```bash
pip install -r requirements.txt
```

Keep `.env` next to the notebooks. It's in `.gitignore`, so it never gets committed.
