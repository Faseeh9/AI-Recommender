/* app.js - Client-Side Interactive Logic for AI Movie Recommender */

document.addEventListener('DOMContentLoaded', () => {
  // DOM Elements
  const genresGrid = document.getElementById('genres-grid');
  const tagsGrid = document.getElementById('tags-grid');
  const searchInput = document.getElementById('search-input');
  const ratingSlider = document.getElementById('rating-slider');
  const ratingVal = document.getElementById('rating-val');
  const yearSlider = document.getElementById('year-slider');
  const yearVal = document.getElementById('year-val');
  const algoSelect = document.getElementById('algorithm-select');
  const btnSubmit = document.getElementById('btn-submit');
  const cardsContainer = document.getElementById('cards-container');
  const resultCount = document.getElementById('result-count');

  // State
  const selectedGenres = new Set();
  const selectedTags = new Set();

  // 1. Update Slider Value Readouts
  ratingSlider.addEventListener('input', (e) => {
    ratingVal.textContent = `${e.target.value}★`;
  });

  yearSlider.addEventListener('input', (e) => {
    yearVal.textContent = e.target.value;
  });

  // 2. Fetch Initial Dataset Metadata & Populate Pills
  async function fetchOptions() {
    try {
      const res = await fetch('/api/options');
      const data = await res.json();

      // Render Genre Pills
      genresGrid.innerHTML = '';
      data.genres.forEach(genre => {
        const pill = document.createElement('div');
        pill.className = 'pill';
        pill.textContent = genre;
        pill.addEventListener('click', () => {
          pill.classList.toggle('selected');
          if (selectedGenres.has(genre)) {
            selectedGenres.delete(genre);
          } else {
            selectedGenres.add(genre);
          }
        });
        genresGrid.appendChild(pill);
      });

      // Render Tag Pills
      tagsGrid.innerHTML = '';
      data.tags.forEach(tag => {
        const pill = document.createElement('div');
        pill.className = 'pill';
        pill.textContent = tag;
        pill.addEventListener('click', () => {
          pill.classList.toggle('selected');
          if (selectedTags.has(tag)) {
            selectedTags.delete(tag);
          } else {
            selectedTags.add(tag);
          }
        });
        tagsGrid.appendChild(pill);
      });

      // Trigger initial recommendations
      fetchRecommendations();

    } catch (err) {
      console.error('Error fetching options:', err);
      resultCount.textContent = 'Server connection failed';
    }
  }

  // Emoji helper for card covers
  const genreEmojis = {
    'Sci-Fi': '🚀', 'Action': '💥', 'Drama': '🎭', 'Comedy': '😂',
    'Crime': '🔍', 'Animation': '🎨', 'Horror': '👻', 'Music': '🎵',
    'Adventure': '🌍', 'Thriller': '⚡', 'Romance': '💖', 'Mystery': '🕵️'
  };

  function getMovieEmoji(genres) {
    for (const g of genres) {
      if (genreEmojis[g]) return genreEmojis[g];
    }
    return '🎬';
  }

  // 3. Compute Recommendations via API Call
  async function fetchRecommendations() {
    btnSubmit.disabled = true;
    btnSubmit.innerHTML = '<span>⚡</span> Computing Scores...';

    const payload = {
      user_genres: Array.from(selectedGenres),
      user_tags: Array.from(selectedTags),
      search_query: searchInput.value.trim(),
      min_rating: parseFloat(ratingSlider.value),
      min_year: parseInt(yearSlider.value, 10),
      algorithm: algoSelect.value,
      top_n: 9
    };

    try {
      const res = await fetch('/api/recommend', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      const data = await res.json();

      renderCards(data.recommendations, data.algorithm);
    } catch (err) {
      console.error('Error computing recommendations:', err);
      cardsContainer.innerHTML = `
        <div class="empty-state">
          <div class="empty-icon">⚠️</div>
          <h3>Failed to calculate recommendations</h3>
          <p>Make sure server.py is running on http://localhost:8000</p>
        </div>
      `;
    } finally {
      btnSubmit.disabled = false;
      btnSubmit.innerHTML = '<span>⚡</span> Compute Recommendations';
    }
  }

  // 4. Render Recommendation Cards
  function renderCards(movies, algorithm) {
    cardsContainer.innerHTML = '';
    resultCount.textContent = `Found ${movies.length} matches (${algorithm.toUpperCase()} Logic)`;

    if (movies.length === 0) {
      cardsContainer.innerHTML = `
        <div class="empty-state">
          <div class="empty-icon">🍿</div>
          <h3>No Movies Match Your Criteria</h3>
          <p>Try lowering your minimum IMDb rating or earliest release year filters!</p>
        </div>
      `;
      return;
    }

    movies.forEach(movie => {
      const card = document.createElement('div');
      card.className = 'movie-card';

      const match = movie.match;
      const emoji = getMovieEmoji(movie.genres);

      const reasonsHtml = match.reasons.map(r => `<span class="reason-chip">✓ ${r}</span>`).join('');
      const genresHtml = movie.genres.join(' • ');

      card.innerHTML = `
        <div class="card-banner">
          <span>${emoji}</span>
          <div class="score-tag">
            <span>⚡</span> ${match.match_percentage}%
          </div>
        </div>
        <div class="card-body">
          <div class="movie-title">${movie.title}</div>
          <div class="movie-meta">
            <span>📅 ${movie.year}</span>
            <span>🎬 ${movie.director}</span>
            <span class="imdb-star">★ ${movie.rating}</span>
          </div>

          <div class="match-bar-container">
            <div class="match-bar-label">
              <span>Match Fit Score</span>
              <span>${match.match_percentage}%</span>
            </div>
            <div class="match-bar-bg">
              <div class="match-bar-fill" style="width: ${match.match_percentage}%"></div>
            </div>
          </div>

          <div class="movie-desc">${movie.description}</div>

          <div class="reasons-list">
            ${reasonsHtml}
          </div>
        </div>
      `;

      cardsContainer.appendChild(card);
    });
  }

  // Event Listeners
  btnSubmit.addEventListener('click', fetchRecommendations);
  algoSelect.addEventListener('change', fetchRecommendations);

  // Initialize
  fetchOptions();
});
