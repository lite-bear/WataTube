const DEFAULT_INSTANCES = [
    'https://pipedapi.kavin.rocks',
    'https://api.piped.privacy.com.de',
    'https://pipedapi.moomoo.me',
    'https://pipedapi.smnz.de',
    'https://pipedapi.adminforge.de',
    'https://pipedapi.kavin.rocks'
];

class WatatubeApp {
    constructor() {
        this.apiInstance = localStorage.getItem('watatube_instance') || DEFAULT_INSTANCES[0];
        this.init();
    }

    init() {
        this.renderHeader();
        this.renderSidebar();
        this.highlightActiveLink();

        // Setup search listener
        const form = document.getElementById('search-form');
        if (form) {
            form.addEventListener('submit', (e) => {
                e.preventDefault();
                const query = document.getElementById('search-input').value;
                if (query.trim()) {
                    window.location.href = `search.html?q=${encodeURIComponent(query)}`;
                }
            });
        }
    }

    setInstance(url) {
        this.apiInstance = url;
        localStorage.setItem('watatube_instance', url);
    }

    async fetchJson(endpoint) {
        const res = await fetch(`${this.apiInstance}${endpoint}`);
        if (!res.ok) throw new Error(`API Error: ${res.status}`);
        return res.json();
    }

    renderHeader() {
        const headerHtml = `
            <div class="logo">
                <span>▶</span> Watatube
            </div>
            <form id="search-form" class="search-bar">
                <input type="text" id="search-input" placeholder="検索">
                <button type="submit">🔍</button>
            </form>
            <div style="display: flex; gap: 16px; align-items: center;">
                <a href="settings.html" style="text-decoration: none; color: white;">🛡️</a>
            </div>
        `;
        document.querySelector('header').innerHTML = headerHtml;
    }

    renderSidebar() {
        const sidebarHtml = `
            <nav>
                <a href="index.html" id="nav-home"><span>🏠</span> ホーム</a>
                <a href="settings.html" id="nav-settings"><span>🛡️</span> 設定</a>
            </nav>
        `;
        document.querySelector('aside').innerHTML = sidebarHtml;
    }

    highlightActiveLink() {
        const path = window.location.pathname;
        if (path.includes('index.html') || path.endsWith('/')) {
            document.getElementById('nav-home')?.classList.add('active');
        } else if (path.includes('settings.html')) {
            document.getElementById('nav-settings')?.classList.add('active');
        }
    }

    showLoading() {
        const div = document.createElement('div');
        div.className = 'loading-overlay';
        div.id = 'loading';
        div.innerHTML = '<div class="spinner"></div>';
        document.body.appendChild(div);
    }

    hideLoading() {
        const el = document.getElementById('loading');
        if (el) el.remove();
    }

    formatDuration(seconds) {
        const m = Math.floor(seconds / 60);
        const s = seconds % 60;
        return `${m}:${s.toString().padStart(2, '0')}`;
    }

    createVideoCard(video) {
        const card = document.createElement('a');
        card.className = 'video-card';
        card.href = `watch.html?id=${video.url.split('=')[1]}`;

        card.innerHTML = `
            <div class="video-thumbnail">
                <img src="${video.thumbnail}" loading="lazy">
                <span class="video-duration">${this.formatDuration(video.duration)}</span>
            </div>
            <div class="video-info">
                <div class="video-avatar"></div>
                <div class="video-details">
                    <div class="video-title">${video.title}</div>
                    <div class="video-meta">
                        ${video.uploaderName}<br>
                        ${video.views} views • ${video.uploaded}
                    </div>
                </div>
            </div>
        `;
        return card;
    }
}

const app = new WatatubeApp();
