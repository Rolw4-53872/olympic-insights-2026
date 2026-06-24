document.addEventListener('DOMContentLoaded', async () => {
    const map = L.map('world-map', {
        center: [25, 10],
        zoom: 2,
        minZoom: 2,
        maxZoom: 8,
        zoomControl: true,
        scrollWheelZoom: true
    });

    L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png', {
        attribution: '&copy; OpenStreetMap &copy; CARTO',
        maxZoom: 19
    }).addTo(map);

    try {
        const res = await fetch('/api/tweets-by-country');
        const data = await res.json();
        if (!data.length) return;

        const maxTweets = Math.max(...data.map(d => d.tweets));

        data.forEach(d => {
            if (!d.lat || !d.lng) return;

            const ratio = d.tweets / maxTweets;
            const radius = Math.max(8, Math.min(40, ratio * 40));
            let color;
            if (ratio > 0.5) color = '#e74c3c';
            else if (ratio > 0.2) color = '#f39c12';
            else color = '#2ecc71';

            const sentimentColor = d.sentiment > 0.6 ? '#2ecc71' : d.sentiment > 0.4 ? '#f39c12' : '#e74c3c';
            const sentimentLabel = d.sentiment > 0.6 ? 'Positive' : d.sentiment > 0.4 ? 'Mixed' : 'Negative';

            const circle = L.circleMarker([d.lat, d.lng], {
                radius: radius,
                fillColor: color,
                color: sentimentColor,
                weight: 3,
                opacity: 0.9,
                fillOpacity: 0.5
            }).addTo(map);

            circle.bindPopup(`
                <div class="map-popup">
                    <h6 class="mb-2">${d.country}</h6>
                    <div class="stat-row"><span class="stat-label">Tweets</span><span class="stat-value">${d.tweets.toLocaleString()}</span></div>
                    <div class="stat-row"><span class="stat-label">Sentiment</span><span class="stat-value" style="color:${sentimentColor}">${sentimentLabel} (${(d.sentiment * 100).toFixed(0)}%)</span></div>
                    <div class="stat-row"><span class="stat-label">Likes</span><span class="stat-value">${d.likes.toLocaleString()}</span></div>
                    <div class="stat-row"><span class="stat-label">Retweets</span><span class="stat-value">${d.retweets.toLocaleString()}</span></div>
                </div>
            `, { className: 'dark-popup' });

            circle.on('click', () => loadCountryDetail(d.country));
        });
    } catch(e) {
        console.error('Map data error:', e);
    }
});

async function loadCountryDetail(countryName) {
    const panel = document.getElementById('country-info');
    panel.innerHTML = '<div class="text-center py-3"><div class="spinner-border spinner-border-sm text-primary"></div></div>';

    try {
        const res = await fetch(`/api/country/${encodeURIComponent(countryName)}`);
        const d = await res.json();

        const sentimentColor = d.avg_sentiment > 0.6 ? '#2ecc71' : d.avg_sentiment > 0.4 ? '#f39c12' : '#e74c3c';

        let html = `
            <h5 class="text-warning mb-3">${d.country}</h5>
            <div class="detail-item"><span class="detail-label">Total Tweets</span><span class="detail-value">${d.tweets.toLocaleString()}</span></div>
            <div class="detail-item"><span class="detail-label">Users</span><span class="detail-value">${d.users.toLocaleString()}</span></div>
            <div class="detail-item"><span class="detail-label">Avg Sentiment</span><span class="detail-value" style="color:${sentimentColor}">${(d.avg_sentiment * 100).toFixed(0)}%</span></div>
            <div class="detail-item"><span class="detail-label">Top Sport</span><span class="detail-value">${d.top_sport}</span></div>
            <div class="detail-item"><span class="detail-label">Top Athlete</span><span class="detail-value">${d.top_athlete}</span></div>`;

        if (d.medals) {
            html += `
            <hr class="border-secondary my-3">
            <h6 class="text-white mb-2"><i class="bi bi-trophy me-1"></i>Medals</h6>
            <div class="detail-item"><span class="detail-label" style="color:#ffd700">Gold</span><span class="detail-value">${d.medals.gold}</span></div>
            <div class="detail-item"><span class="detail-label" style="color:#c0c0c0">Silver</span><span class="detail-value">${d.medals.silver}</span></div>
            <div class="detail-item"><span class="detail-label" style="color:#cd7f32">Bronze</span><span class="detail-value">${d.medals.bronze}</span></div>`;
        }

        panel.innerHTML = html;
    } catch(e) {
        panel.innerHTML = '<p class="text-danger">Failed to load details</p>';
    }
}
