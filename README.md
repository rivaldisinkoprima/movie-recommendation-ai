# 🎬 Movie Recommendation System (TMDB Dataset)

AI-based **Movie Recommendation System** built with Python and Machine Learning.
This project recommends movies similar to a user-selected movie using **Content-Based Filtering** and **Natural Language Processing (NLP)**.

The dataset is automatically downloaded from Kaggle using **kagglehub**, so no manual dataset download is required.

---

# 🚀 Features

* Automatic dataset download from Kaggle
* NLP-based movie similarity analysis
* Content-Based Recommendation
* Cosine Similarity matching
* Modular pipeline (data preparation → training → recommendation)

---

# 📊 Dataset

Dataset used in this project:

The Movie Database (TMDB) Comprehensive Dataset

Source:
https://www.kaggle.com/datasets/rishabhkumar2003/the-movie-database-tmdb-comprehensive-dataset

Dataset contains:

* movie title
* movie description (overview)
* genres
* cast and crew
* ratings

The dataset will be automatically downloaded using the **kagglehub** Python library.

---

# 🧠 How the Recommendation Works

The recommendation system works using **Content-Based Filtering**.

Steps:

1. Movie descriptions are processed using NLP.
2. Text is converted to numerical vectors using **TF-IDF Vectorization**.
3. Similarity between movies is calculated using **Cosine Similarity**.
4. The system recommends movies with the highest similarity scores.

Example:

Input:

Movie: Interstellar

Output:

Recommended Movies:

* The Martian
* Gravity
* Arrival
* Inception
* Ad Astra

---

# 📁 Project Structure

movie-recommendation-ai

```
movie-recommendation-ai
│
├── dataset_loader.py
├── prepare_data.py
├── train_model.py
├── recommend.py
├── requirements.txt
└── README.md
```

Explanation:

dataset_loader.py
Download dataset automatically from Kaggle.

prepare_data.py
Clean and prepare the dataset.

train_model.py
Train the machine learning model.

recommend.py
Run the movie recommendation system.

requirements.txt
List of Python dependencies.

---

# ⚙️ Installation

Clone the repository:

```
git clone https://github.com/yourusername/movie-recommendation-ai.git
cd movie-recommendation-ai
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# 📥 Download Dataset

Run:

```
python dataset_loader.py
```

The dataset will be automatically downloaded from Kaggle and stored in the local cache.

---

# 🧹 Prepare Dataset

Run:

```
python prepare_data.py
```

This step will:

* clean the dataset
* remove missing values
* generate a processed dataset

---

# 🏋️ Train the Model

Run:

```
python train_model.py
```

This will generate two files:

```
movies.pkl
similarity.pkl
```

These files contain the trained recommendation model.

---

# 🎥 Run the Recommendation System

Run:

```
python recommend.py
```

Example:

```
Enter movie name: Avatar
```

Output:

```
Recommended Movies

Guardians of the Galaxy
Star Trek
The Martian
Interstellar
Gravity
```

---

# 📦 Requirements

Python libraries used:

* pandas
* numpy
* scikit-learn
* kagglehub

Install using:

```
pip install -r requirements.txt
```

---

# 📈 Possible Improvements

Future improvements for this project:

* Web interface using Streamlit
* Movie poster integration using TMDB API
* Hybrid recommendation system
* Deep learning recommendation using TensorFlow
* User-based collaborative filtering

---

# 🧑‍💻 Technologies Used

* Python
* Machine Learning
* Natural Language Processing (NLP)
* TF-IDF Vectorization
* Cosine Similarity
* Kaggle Dataset API

---

# 📜 License

This project is for educational and research purposes.

Dataset license belongs to TMDB and Kaggle.

---

# ⭐ Author

Created as a Machine Learning portfolio project.
