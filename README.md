# COSC 434 — Group 23: Aerial Land-Use Clustering

**Members:** Abdulla Naser Alzaabi (100060888); Saif Mohammed Al shehhi (100060956)  
**Notebook:** COSC434_Group23_Final_Notebook.ipynb  
**Kaggle source:** https://www.kaggle.com/code/abdullanalzaabi/cosc434-project23-uc-merced-clustering-4  
**Reference saved version:** Kaggle Version 5, saved successfully on 18 November 2026.

## Purpose
Unsupervised clustering of UC Merced aerial images using colour histograms and local binary pattern (LBP) texture. K-Means and Ward agglomerative clustering are compared. Category labels are excluded from fitting and model selection.

## Data acquisition
Use the **UC Merced Land Use Dataset** (2,100 TIFF aerial images, 21 categories, 100 images/category). The notebook used the Kaggle dataset titled **UC Merced Land Use Dataset**, uploaded by **Abdul Hasib Uddin**, attached as Kaggle input. Original source: https://vision.ucmerced.edu/datasets/ . Verify that the downloaded copy contains 21 folders with 100 images each. Do not include image files in the submission ZIP. Review original dataset terms before redistribution.

In Kaggle: open the notebook, choose **Add Input**, search for the uploader's dataset, attach it, and run all cells. The notebook recursively searches `/kaggle/input` for `.jpg`, `.jpeg`, `.png`, `.tif`, `.tiff` images.

## Environment
Python 3 in Kaggle Notebook, CPU execution (no GPU or HPC required). Libraries: numpy, pandas, matplotlib, Pillow, scikit-learn, scikit-image, and notebook/IPython. The latest notebook recorded these versions: Python 3.13.18, NumPy 2.1.3, pandas 2.3.3, scikit-learn 1.6.1, scikit-image 0.25.2, Pillow 13.0.0, Matplotlib 3.10.0. The requirements file records these versions. The notebook is intended for Kaggle's standard Python environment; compatibility may differ on other releases.

## Reproduction
1. Open the notebook in Kaggle and attach the UC Merced dataset.
2. Ensure a CPU notebook session and choose **Run All** / **Save & Run All**.
3. Check dataset verification: 2,100 images / 21 categories.
4. Review image resizing (128 x 128), RGB histograms (48 dimensions), LBP histograms (10 dimensions), combined features (58 dimensions).
5. Follow the 80/20 split and development-only StandardScaler fitting.
6. Run K-Means / hierarchical comparisons, silhouette-based k selection, seed stability, 90-degree rotation, and final transductive ARI/NMI evaluation.
7. Inspect category-vs-cluster heatmap and concentration summaries.

## Experimental settings
- Split: `train_test_split(np.arange(len(image_files)), test_size=0.20, random_state=42)`; 1,680 development and 420 evaluation images. No class stratification.
- **Fixed split manifest:** `split_manifest.csv` records the exact 1,680 development and 420 evaluation image paths from the successful original experiments, relative to `/kaggle/input`. It contains 2,100 unique paths. The original notebook still uses `os.walk` enumeration and `train_test_split` and does **not automatically load the manifest**. A different enumeration order may change the index-based split and numerical results. To reproduce the original split independent of file enumeration, follow the procedure below.

### Exact split reproduction on a fresh Kaggle run
1. Attach the same UC Merced dataset and upload `split_manifest.csv` to the session (for example `/kaggle/working/split_manifest.csv`).
2. Run the notebook's image discovery and feature extraction cells as usual.
3. **Replace the original `train_test_split` cell** with the code in `fixed_split_cell.py` (or paste it as a code cell instead of running the original split cell). It maps relative image paths to the recorded development/evaluation indices and then fits scalers on development data. Do not run both split cells.
4. Run the remaining experiments. The original outputs remain reference results; small differences can arise from dependency/platform changes.
5. This manifest is an internal split record, not an independent external dataset or a claim of unseen-image generalization. Final clustering is transductive.

- Colour features: 16-bin histogram per RGB channel, each channel normalized to sum to one.
- Texture: uniform LBP with P=8, R=1, 10-bin normalized histogram.
- StandardScaler fitted on development subset, then applied to evaluation subset.
- Baselines: K-Means and Ward agglomerative, k=21; K-Means `n_init=10`, seed 42.
- k search: 15, 18, 21, 24 for colour-only K-Means; silhouette sampled at 1,000 images with seed 42.
- Stability: seeds 0, 1, 2, 3, 42; ARI relative to seed 0.
- Rotation: 90 degrees, fixed colour scaler and K-Means model; histogram representation is rotation invariant by construction.
- Final evaluation: k=24 colour-only K-Means fitted on all 2,100 images without labels; labels of the 420 evaluation images used only for ARI/NMI. **Transductive**, not an unseen-image test.

## Reported outputs (from successful Kaggle Version 5)
| Method / representation (k=21) | Sampled silhouette |
|---|---:|
| K-Means / colour | 0.1032 |
| K-Means / colour + texture | 0.0920 |
| Ward / colour | 0.0758 |
| Ward / colour + texture | 0.0872 |

Colour K-Means silhouette by k: 15 = 0.1047; 18 = 0.1030; 21 = 0.1032; 24 = 0.1104. Selected k=24 **among tested candidates**. Mean seed-stability ARI = 0.5128; 90-degree rotation ARI = 1.0000. Final transductive evaluation: ARI = 0.1068; NMI = 0.3656.

## Runtime and hardware
The notebook was run successfully on Kaggle CPU. Recorded environment: Linux x86_64, 4 logical CPU cores, Python 3.13.18. CPU architecture is x86_64; specific CPU model was not reported. **Saved Kaggle Version 5 runtime: 2 minutes 39 seconds**, as displayed in the saved-version run details (18 November 2026). Do not confuse the interactive session duration with execution runtime. Do not treat the browser/laptop as the execution hardware.

## Limitations
Silhouette scores are low; the strongest tested development configuration does not necessarily maximize agreement with true land-use classes. Colour histogram invariance explains perfect rotation agreement but does not imply semantic understanding. The selection grid was limited and hierarchical clustering was compared at k=21 only. No pretrained models were used. 
