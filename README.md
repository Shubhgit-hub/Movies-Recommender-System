Movie Recommender System
A content-based movie recommender system that suggests similar movies based on user selection. This project uses machine learning techniques to calculate similarity between movies and provides an interactive web interface built with Streamlit.

🚀 Features
Search & Recommend: Select a movie from a dropdown of 5,000+ movies.

Similarity Scoring: Uses Vectorization and Cosine Similarity to find the closest matches.

Poster Fetching: (Assuming app.py uses an API) Displays high-quality movie posters using The Movie Database (TMDB) API.

Web Interface: Clean and responsive UI powered by Streamlit.

🛠️ Tech Stack
Language: Python

Libraries: Pandas, Scikit-learn, Streamlit, Pickle

Frontend: Streamlit

Deployment: Streamlit Cloud / Heroku (via procfile)

📂 Project Structure
app.py: The main entry point for the Streamlit application.

movies.pkl: Pickled DataFrame containing movie metadata.

similarity.pkl: Pre-computed similarity matrix for fast recommendations.

requirements.txt: List of dependencies required to run the project.

setup.sh & procfile: Configuration files for cloud deployment.

⚙️ Installation & Setup
Clone the repository:

Bash
git clone https://github.com/Shubhgit-hub/Movies-Recommender-System.git
cd Movies-Recommender-System
Create a virtual environment (Optional but recommended):

Bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install dependencies:

Bash
pip install -r requirements.txt
Run the application:

Bash
streamlit run app.py
🧠 How it Works
Data Preprocessing: Movies are processed to create "tags" (combining genres, overview, cast, and crew).

Vectorization: Tags are converted into vectors using CountVectorizer.

Similarity: Cosine similarity is calculated between vectors to determine how "close" two movies are to each other.

Pickling: The processed data and similarity matrix are stored as .pkl files for real-time use in the app.

Author: Shubham Yadav
