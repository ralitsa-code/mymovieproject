const moviesContainer = document.getElementById('movies-container');
const searchForm = document.getElementById('movie-search-form');
let allMovies = [];

searchForm.addEventListener('submit', event => {
    event.preventDefault();
    filterMovies();
});

async function getAllMovies() {
    let url = '/api/movies/';
    let movies = [];

    while (url) {
        const response = await fetch(url);
        const data = await response.json();

        movies = movies.concat(data.results);
        url = data.next;
    }

    return movies;
}

function renderMovies(movies) {
    if (movies.length === 0) {
    moviesContainer.innerHTML = '<p>No movies found.</p>';
    return;
}
    const moviesHTML = movies.map(movie => {
        const genres = movie.genre.length
            ? movie.genre.map(genre => genre.name).join(', ')
            : 'Not specified';

        const directors = movie.director.length
            ? movie.director.map(director =>
                `${director.first_name} ${director.last_name}`
            ).join(', ')
            : 'Not specified';

        return `
            <article class="movie-card">
                <div class="movie-poster">
                    <a href="/movies/${movie.id}/">
                        <img src="${movie.picture}" alt="${movie.title}">
                    </a>
                </div>

                <div class="movie-info">
                    <h2>
                        <a href="/movies/${movie.id}/">${movie.title}</a>
                    </h2>

                    <p class="movie-year">${movie.year}</p>

                    <p><strong>Genre:</strong> ${genres}</p>
                    <p><strong>Director:</strong> ${directors}</p>

                    <p class="movie-description">
                        ${movie.description}
                    </p>
                </div>
            </article>
        `;
    }).join('');

    moviesContainer.innerHTML = moviesHTML;
}

function filterMovies() {
    const search = searchForm.elements.search.value.trim().toLowerCase();
    const sort = searchForm.elements.sort.value;

    let filteredMovies = allMovies.filter(movie =>
        movie.title.toLowerCase().includes(search)
    );

    if (sort === 'year_desc') {
        filteredMovies.sort((a, b) => b.year - a.year);
    } else if (sort === 'year_asc') {
        filteredMovies.sort((a, b) => a.year - b.year);
    }

    renderMovies(filteredMovies);
}

getAllMovies().then(movies => {
    allMovies = movies;
    renderMovies(allMovies);
});