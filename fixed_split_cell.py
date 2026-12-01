# Replacement for the original split/scaling cell. Run after feature extraction.
# The manifest file must be available in /kaggle/working/.
import os
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

manifest = pd.read_csv('/kaggle/working/split_manifest.csv')
assert len(manifest) == 2100
assert manifest['image_path'].is_unique
assert manifest['split'].value_counts().to_dict() == {'development': 1680, 'evaluation': 420}
path_to_idx = {os.path.relpath(p, '/kaggle/input'): i for i, p in enumerate(image_files)}
missing = set(manifest['image_path']) - set(path_to_idx)
assert not missing, f'Missing images: {list(missing)[:5]}'
dev_idx = np.array([path_to_idx[p] for p in manifest.loc[manifest['split'] == 'development', 'image_path']])
eval_idx = np.array([path_to_idx[p] for p in manifest.loc[manifest['split'] == 'evaluation', 'image_path']])
assert len(set(dev_idx) & set(eval_idx)) == 0
color_scaler = StandardScaler()
combined_scaler = StandardScaler()
color_dev = color_scaler.fit_transform(color_features[dev_idx])
color_eval = color_scaler.transform(color_features[eval_idx])
combined_dev = combined_scaler.fit_transform(combined_features[dev_idx])
combined_eval = combined_scaler.transform(combined_features[eval_idx])
print('Fixed split:', len(dev_idx), len(eval_idx))
