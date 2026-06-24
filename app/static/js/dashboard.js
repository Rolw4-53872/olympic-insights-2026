document.addEventListener('DOMContentLoaded', async () => {
    await loadKPIs();
    await Promise.all([
        loadTweetsOverTime(),
        loadTweetsByLanguage(),
        loadTweetsBySport(),
        loadTopHashtags(),
        loadEngagement(),
        loadSentimentTimeline(),
        loadTopAthletes()
    ]);
});

async function loadKPIs() {
    try {
        const res = await fetch('/api/kpis');
        const d = await res.json();
        document.getElementById('kpi-tweets').textContent = formatNumber(d.total_tweets);
        document.getElementById('kpi-users').textContent = formatNumber(d.total_users);
        document.getElementById('kpi-countries').textContent = d.total_countries;
        document.getElementById('kpi-sports').textContent = d.total_sports;
        document.getElementById('kpi-engagement').textContent = formatNumber(d.total_engagement);

        updateGauge('gauge-positive', d.positive_pct, 'positive');
        updateGauge('gauge-neutral', d.neutral_pct, 'neutral');
        updateGauge('gauge-negative', d.negative_pct, 'negative');
    } catch(e) { console.error('KPIs error:', e); }
}

function updateGauge(id, pct, type) {
    const el = document.getElementById(id);
    el.querySelector('span').textContent = pct + '%';
    const colors = { positive: '#2ecc71', neutral: '#95a5a6', negative: '#e74c3c' };
    el.style.background = `conic-gradient(${colors[type]} ${pct * 3.6}deg, rgba(255,255,255,0.05) 0deg)`;
}

async function loadTweetsOverTime() {
    const res = await fetch('/api/tweets-over-time');
    const data = await res.json();
    new Chart(document.getElementById('chart-tweets-time'), {
        type: 'line',
        data: {
            labels: data.map(d => d.date),
            datasets: [{
                label: 'Tweets',
                data: data.map(d => d.count),
                borderColor: '#3498db',
                backgroundColor: 'rgba(52,152,219,0.1)',
                fill: true,
                tension: 0.4,
                pointRadius: 3,
                pointHoverRadius: 6
            }]
        },
        options: {
            responsive: true,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false }, ticks: { maxTicksLimit: 10 } },
                y: { beginAtZero: true }
            }
        }
    });
}

async function loadTweetsByLanguage() {
    const res = await fetch('/api/tweets-by-language');
    const data = await res.json();
    const colors = ['#3498db','#e74c3c','#2ecc71','#f1c40f','#9b59b6','#e67e22','#1abc9c','#34495e','#95a5a6','#d35400'];
    new Chart(document.getElementById('chart-language'), {
        type: 'doughnut',
        data: {
            labels: data.map(d => d.language),
            datasets: [{ data: data.map(d => d.count), backgroundColor: colors, borderWidth: 0 }]
        },
        options: {
            responsive: true,
            plugins: { legend: { position: 'bottom', labels: { padding: 8 } } }
        }
    });
}

async function loadTweetsBySport() {
    const res = await fetch('/api/tweets-by-sport');
    const data = await res.json();
    new Chart(document.getElementById('chart-sports'), {
        type: 'bar',
        data: {
            labels: data.map(d => d.sport),
            datasets: [{
                label: 'Tweets',
                data: data.map(d => d.count),
                backgroundColor: 'rgba(52,152,219,0.7)',
                borderRadius: 6
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            plugins: { legend: { display: false } },
            scales: {
                x: { beginAtZero: true },
                y: { grid: { display: false }, ticks: { font: { size: 11 } } }
            }
        }
    });
}

async function loadTopHashtags() {
    const res = await fetch('/api/top-hashtags');
    const data = await res.json();
    const colors = data.map((_, i) => `hsl(${(i * 24) + 200}, 70%, 55%)`);
    new Chart(document.getElementById('chart-hashtags'), {
        type: 'bar',
        data: {
            labels: data.map(d => '#' + d.tag),
            datasets: [{
                label: 'Frequency',
                data: data.map(d => d.frequency),
                backgroundColor: colors,
                borderRadius: 6
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            plugins: { legend: { display: false } },
            scales: {
                x: { beginAtZero: true },
                y: { grid: { display: false }, ticks: { font: { size: 11 } } }
            }
        }
    });
}

async function loadEngagement() {
    const res = await fetch('/api/engagement');
    const data = await res.json();
    new Chart(document.getElementById('chart-engagement'), {
        type: 'line',
        data: {
            labels: data.map(d => d.date),
            datasets: [
                { label: 'Likes', data: data.map(d => d.likes), borderColor: '#e74c3c', backgroundColor: 'rgba(231,76,60,0.1)', fill: true, tension: 0.4, pointRadius: 2 },
                { label: 'Retweets', data: data.map(d => d.retweets), borderColor: '#2ecc71', backgroundColor: 'rgba(46,204,113,0.1)', fill: true, tension: 0.4, pointRadius: 2 },
                { label: 'Replies', data: data.map(d => d.replies), borderColor: '#3498db', backgroundColor: 'rgba(52,152,219,0.1)', fill: true, tension: 0.4, pointRadius: 2 }
            ]
        },
        options: {
            responsive: true,
            scales: {
                x: { grid: { display: false }, ticks: { maxTicksLimit: 10 } },
                y: { beginAtZero: true }
            },
            plugins: { legend: { labels: { boxWidth: 10 } } }
        }
    });
}

async function loadSentimentTimeline() {
    const res = await fetch('/api/sentiment-timeline');
    const data = await res.json();
    new Chart(document.getElementById('chart-sentiment'), {
        type: 'bar',
        data: {
            labels: data.map(d => d.date),
            datasets: [
                { label: 'Positive', data: data.map(d => d.positive), backgroundColor: '#2ecc71', borderRadius: 3 },
                { label: 'Neutral', data: data.map(d => d.neutral), backgroundColor: '#95a5a6', borderRadius: 3 },
                { label: 'Negative', data: data.map(d => d.negative), backgroundColor: '#e74c3c', borderRadius: 3 }
            ]
        },
        options: {
            responsive: true,
            scales: {
                x: { stacked: true, grid: { display: false }, ticks: { maxTicksLimit: 8, font: { size: 10 } } },
                y: { stacked: true }
            },
            plugins: { legend: { labels: { boxWidth: 10 } } }
        }
    });
}

async function loadTopAthletes() {
    const res = await fetch('/api/top-athletes');
    const data = await res.json();
    const colors = ['#f1c40f','#e67e22','#e74c3c','#9b59b6','#3498db','#1abc9c','#2ecc71','#34495e','#95a5a6','#d35400'];
    new Chart(document.getElementById('chart-athletes'), {
        type: 'bar',
        data: {
            labels: data.map(a => a.name),
            datasets: [{
                label: 'Mentions',
                data: data.map(a => a.mentions),
                backgroundColor: colors,
                borderRadius: 6
            }]
        },
        options: {
            responsive: true,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false }, ticks: { font: { size: 11 } } },
                y: { beginAtZero: true }
            }
        }
    });
}
