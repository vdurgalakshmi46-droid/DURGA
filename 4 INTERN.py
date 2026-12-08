<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Simple Weather App</title>
  <style>
    body { font-family: sans-serif; max-width: 400px; margin: 50px auto; padding: 0 15px; }
    form { display: flex; gap: 8px; margin-bottom: 20px; }
    input { flex: 1; padding: 8px; }
    button { padding: 8px 14px; cursor: pointer; }
    .card { border: 1px solid #ddd; border-radius: 8px; padding: 16px; display: none; }
    .error { color: #d32f2f; }
  </style>
</head>
<body>

  <h2>Weather Dashboard</h2>

  <form id="search-form">
    <input type="text" id="city-input" placeholder="Enter city name..." required />
    <button type="submit">Search</button>
  </form>

  <p id="status"></p>

  <div id="weather-card" class="card">
    <h3 id="city"></h3>
    <p><strong>Temperature:</strong> <span id="temp"></span></p>
    <p><strong>Humidity:</strong> <span id="humidity"></span></p>
  </div>

  <script>
    const form = document.getElementById('search-form');
    const input = document.getElementById('city-input');
    const status = document.getElementById('status');
    const card = document.getElementById('weather-card');

    async function getWeather(city) {
      status.textContent = 'Loading...';
      status.className = '';
      card.style.display = 'none';

      try {
        // 1. Fetch coordinates from city name
        const geoRes = await fetch(`https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(city)}&count=1`);
        if (!geoRes.ok) throw new Error('Failed to fetch location');
        const geoData = await geoRes.json();

        if (!geoData.results) throw new Error('City not found');
        const { latitude, longitude, name, country } = geoData.results[0];

        // 2. Fetch live weather using coordinates
        const weatherRes = await fetch(`https://api.open-meteo.com/v1/forecast?latitude=${latitude}&longitude=${longitude}&current=temperature_2m,relative_humidity_2m`);
        if (!weatherRes.ok) throw new Error('Failed to fetch weather');
        const data = await weatherRes.json();

        // 3. Parse nested JSON & update DOM
        document.getElementById('city').textContent = `${name}, ${country}`;
        document.getElementById('temp').textContent = `${data.current.temperature_2m} ${data.current_units.temperature_2m}`;
        document.getElementById('humidity').textContent = `${data.current.relative_humidity_2m}${data.current_units.relative_humidity_2m}`;

        status.textContent = '';
        card.style.display = 'block';
      } catch (err) {
        status.textContent = err.message;
        status.className = 'error';
      }
    }

    form.addEventListener('submit', e => {
      e.preventDefault();
      getWeather(input.value.trim());
    });
  </script>
</body>
</html>