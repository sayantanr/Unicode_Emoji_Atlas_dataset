# Unicode_Emoji_Atlas

**Unicode_Emoji_Atlas** is a massive, high-diversity dataset featuring over **500,000 rendered images** derived from the full Unicode emoji spectrum. Designed for computer vision research, generative modeling, and multi-class classification, this dataset provides a standardized, high-quality benchmark for emoji-related machine learning tasks.

---

## 📊 Dataset Statistics

The dataset is partitioned into training and testing sets to facilitate robust model evaluation.

| Metric | Value |
| --- | --- |
| **Total Images** | 600875 |
| **Unique Emoji Classes** | 5,225 |
| **Train Split (per class)** | 100 images |
| **Test Split (per class)** | 15 images |
| **Resolution** | 64x64 (PNG) |

---

## 📂 Data Structure

The dataset is organized by Unicode codepoints to ensure unambiguous class identification. Each folder corresponds to a unique emoji identifier.

```text
Unicode_Emoji_Atlas/
├── train/
│   ├── U+1F600/            # Example: Grinning Face
│   │   ├── U+1F600_000.png
│   │   └── ...
├── test/
│   ├── U+1F600/
│   │   ├── U+1F600_100.png
│   │   └── ...

```

---

## 🛠 Usage

This dataset is compatible with standard deep learning data loaders.

### Loading with PyTorch

```python
from torchvision.datasets import ImageFolder
from torch.utils.data import DataLoader

dataset = ImageFolder(root='./train')
loader = DataLoader(dataset, batch_size=32, shuffle=True)

```

### Loading with TensorFlow/Keras

```python
import tensorflow as tf

train_ds = tf.keras.utils.image_dataset_from_directory(
    './train',
    image_size=(64, 64),
    batch_size=32
)

```

---

## 📝 License

This dataset is released under the **[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)** license, allowing for unrestricted use, modification, and distribution.

---

## ✉️ Contact

* **Creator:** [Sayantan Roy](https://www.kaggle.com/sayantanroy10121999)
* **Feedback:** If you identify any issues with the rendering or dataset integrity, please reach out via my Kaggle profile.

---

*Generated for the Machine Learning community.*
