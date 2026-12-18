# 🎬 Movie Recommendation System

A content-based Movie Recommendation System built using **Python, Streamlit, Pandas, and Machine Learning**. It recommends the top 5 similar movies based on the movie selected by the user.

## 🚀 Live Demo

movie-recommendation-system-gpdq5qbscxh9wtmc2rb5qe.streamlit.app

## ✨ Features

- Select a movie from the available movie collection.
- Get the top 5 similar movie recommendations.
- View movie posters fetched using the TMDB API.
- Interactive and user-friendly interface built with Streamlit.
- Content-based filtering using a precomputed similarity matrix.

## 🛠️ Tech Stack

- **Python** – Core programming language
- **Streamlit** – Web application interface
- **Pandas** – Data handling and processing
- **NumPy** – Numerical operations
- **Scikit-learn** – Machine learning concepts used during model preparation
- **TMDB API** – Fetching movie posters
- **Pickle** – Storing and loading movie data and similarity matrix

## 🧠 How It Works

1. The user selects a movie from the dropdown.
2. The system uses a precomputed similarity matrix to identify similar movies.
3. The top 5 recommended movies are retrieved.
4. Movie posters are fetched from the TMDB API.
5. Recommendations are displayed through the Streamlit interface.

## 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── main.py
├── movies_dict.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

**Note:** `similarity.pkl` is downloaded from Google Drive when the application runs, rather than being stored directly in the GitHub repository because of its large file size.

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Dimple192006/Movie-Recommendation-System.git
```

### 2. Navigate to the project directory

```bash
cd Movie-Recommendation-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your TMDB API key

Create a `.env` file in the project directory:

```env
TMDB_API_KEY=your_tmdb_v3_api_key
```

### 5. Run the application

```bash
streamlit run app.py
```

## 🔑 API Used

This project uses the [TMDB API](https://www.themoviedb.org/settings/api) to fetch movie posters.

## 👩‍💻 Author

**Dimple Aggarwal**

- GitHub: [Dimple192006](https://github.com/Dimple192006)

---

⭐ If you like this project, consider giving the repository a star!
