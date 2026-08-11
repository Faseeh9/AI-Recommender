# 🎬 AI Movie Recommendation Logic (Hybrid System)

A complete, hybrid AI recommendation engine built in Python that matches user preferences with items using **Rule-Based Filtering**, **Set-based Jaccard Similarity**, and **Vector-based Cosine Similarity**.

Includes both an interactive **Terminal CLI** and a modern, high-aesthetic **Web Interface**.

---

## 💡 Recommendation Algorithms

The engine combines three mathematical recommendation models:

1. **Rule-Based Filtering (Hard Logical Cutoffs):**
   Filters out items that fail mandatory rules (e.g., `IMDb Rating >= min_rating`, `Release Year >= min_year`, or required genre membership).

2. **Jaccard Similarity (Categorical Set Overlap):**
   Measures intersection over union between user interest tags/genres and movie metadata:
   $$J(A, B) = \frac{|A \cap B|}{|A \cup B|}$$

3. **Cosine Similarity (Vector Space Scoring):**
   Vectorizes tags, genres, and text descriptions into term-frequency vectors and computes vector similarity:
   $$\text{Cosine}(A, B) = \frac{A \cdot B}{\|A\| \|B\|}$$

4. **Hybrid Weighted Matching:**
   Combines scores using normalized weights to produce a 0–100% Match Percentage and human-readable explanation chips:
   $$\text{Match Score} = w_{\text{jaccard}} \cdot S_{\text{jaccard}} + w_{\text{cosine}} \cdot S_{\text{cosine}} + w_{\text{rating}} \cdot S_{\text{rating}}$$

---

## 📁 File Structure

```text
DecodeLab Project 3/
├── movies_data.py       # Curated movie dataset (20 movies, genres, tags, metadata)
├── recommender.py       # Recommendation engine (Jaccard, Cosine, Rules, Hybrid)
├── test_recommender.py  # Automated unit tests for mathematical correctness
├── cli_app.py           # Interactive terminal CLI application
├── server.py            # Zero-dependency Python HTTP REST API server
├── index.html           # Web UI glassmorphism layout
├── style.css            # Dark mode UI styling system with glowing gradients
├── app.js               # Web UI dynamic pill selection & REST API integration
└── README.md            # Project documentation
```

---

## 🚀 How to Run

### 1. Interactive Terminal CLI
Run the terminal application to select genres, interest tags, and filter rules interactively:
```bash
python cli_app.py
```

### 2. Modern Web UI Dashboard
Launch the lightweight built-in HTTP server:
```bash
python server.py
```
Open your browser and navigate to:
```text
http://localhost:8000
```

### 3. Automated Unit Tests
Run the algorithm unit test suite:
```bash
python -m unittest test_recommender.py
```

---

## 🧪 Key Features

- 🎯 **Hybrid Recommendation Engine:** Switch between Hybrid, Jaccard-only, Cosine-only, or Rule-only matching logic in real time.
- 💬 **Match Explanations:** Explains *why* movies were recommended (e.g., "Matches genre: Sci-Fi | Shares tag: mind-bending | Critically acclaimed (IMDb 8.8)").
- 🎨 **Glassmorphism Web UI:** Built with Vanilla HTML5/CSS3/JS featuring animated progress bars, glowing score badges, tag pill selectors, and range sliders.
- ⚡ **Zero External Dependencies:** Runs natively on standard Python 3.x!
