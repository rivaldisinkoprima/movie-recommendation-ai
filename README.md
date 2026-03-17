# 🎬 Movie Recommendation System (Professional ML Project)

A **Machine Learning project** that recommends movies based on similarity of movie descriptions using **Natural Language Processing (NLP)** and **Content-Based Filtering**.

This project follows a **professional Machine Learning project structure** similar to what is used by ML Engineers in production environments.

---

# 📌 Features

* Automatic dataset download from Kaggle
* Clean Machine Learning project structure
* Data preprocessing pipeline
* TF-IDF vectorization
* Cosine similarity recommendation
* Model persistence using Joblib
* Reproducible ML workflow

---

# 🧠 How the AI Works

The recommendation system uses **Content-Based Filtering**.

Pipeline:

Dataset
↓
Data Cleaning
↓
TF-IDF Feature Extraction
↓
Cosine Similarity Matrix
↓
Movie Recommendation

The system analyzes the **movie overview (description)** and recommends movies with similar content.

---

# 📂 Project Structure

```
movie-recommendation-ml
│
├── data
│   ├── raw
│   └── processed
│
├── models
│
├── src
│   ├── data
│   │   └── dataset_loader.py
│   │
│   ├── features
│   │   └── build_features.py
│   │
│   ├── models
│   │   ├── train_model.py
│   │   └── predict.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

### Folder Explanation

| Folder         | Description                       |
| -------------- | --------------------------------- |
| data/raw       | Original dataset from Kaggle      |
| data/processed | Cleaned dataset used for training |
| src/data       | Dataset downloading script        |
| src/features   | Data preprocessing                |
| src/models     | Model training and prediction     |
| models         | Saved trained models              |

---

# 📊 Dataset

This project uses the dataset:

**The Movie Database (TMDB) Comprehensive Dataset**

The dataset contains information such as:

* Movie titles
* Movie overview (description)
* Genres
* Metadata

The dataset is downloaded automatically using `kagglehub`.

---

# ⚙️ Installation

Clone the repository:

```
git clone https://github.com/yourusername/movie-recommendation-ml.git
cd movie-recommendation-ml
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# 📦 Requirements

Contents of `requirements.txt`:

```
pandas
numpy
scikit-learn
kagglehub
joblib
```

---

# 🚀 How to Run the Project

Run the pipeline in order.

---

## 1️⃣ Download Dataset

```
python src/data/dataset_loader.py
```

This will download the dataset automatically and save it to:

```
data/raw
```

---

## 2️⃣ Preprocess Dataset

```
python src/features/build_features.py
```

This step:

* Cleans dataset
* Removes missing values
* Extracts required columns

Output:

```
data/processed/movies.csv
```

---

## 3️⃣ Train Model

```
python src/models/train_model.py
```

This step will:

* Convert movie descriptions to TF-IDF vectors
* Compute cosine similarity
* Save the trained model

Output:

```
models/movie_similarity.pkl
models/movies.pkl
```

---

## 4️⃣ Run Recommendation

```
python src/models/predict.py
```

Example:

```
Enter movie name: Interstellar
```

Output:

```
Recommended Movies

The Martian
Gravity
Arrival
Ad Astra
Inception
```

---

# 🧪 Example Input & Output

Input:

```
Movie: Avatar
```

Output:

```
Recommended Movies
1. Guardians of the Galaxy
2. John Carter
3. Star Trek
4. Jupiter Ascending
5. The Fifth Element
```

---

# 🧾 .gitignore

Large datasets and trained models are ignored to keep the repository lightweight.

```
data/
models/
__pycache__/
*.pyc
```

---

# 📈 Future Improvements

Possible improvements for this project:

* Build a **Movie Recommendation Web App**
* Add **Movie Posters using TMDB API**
* Implement **Collaborative Filtering**
* Implement **Hybrid Recommendation System**
* Deploy using **Docker**
* Create a **REST API**

---

# 🛠 Technologies Used

* Python
* Pandas
* Scikit-Learn
* TF-IDF Vectorizer
* Cosine Similarity
* KaggleHub

---

# 🎯 Learning Goals

This project demonstrates:

* Machine Learning project structuring
* NLP feature extraction
* Recommendation systems
* Reproducible ML pipelines
* Dataset automation

---

# 📜 License

This project is open source and available under the MIT License.

---

# ⭐ If you like this project

Consider giving it a **star ⭐ on GitHub**!
