import re

with open('Watatube.html', 'r', encoding='utf-8') as f:
    content = f.read()

new_style = '''    <style>
        @import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap');
        :root {
            --background: #050508;
            --foreground: #e8e8f0;
            --primary: #00f0ff;
            --secondary: #1a1a2e;
            --accent: #ff00aa;
            --card-bg: #0d0d1a;
            --hover-bg: #1e1e3a;
            --border: #1e1e3a;
            --gradient-primary: linear-gradient(135deg, #00f0ff, #00ff88);
            --gradient-accent: linear-gradient(135deg, #ff00aa, #ff6b35);
            --glow-primary: 0 0 12px rgba(0,240,255,0.6), 0 0 30px rgba(0,240,255,0.3);
            --glow-accent: 0 0 12px rgba(255,0,170,0.6), 0 0 30px rgba(255,0,170,0.3);
            --shadow-card: 0 8px 32px rgba(0,0,0,0.8);
            --radius-sm: 6px;
            --radius-md: 12px;
            --transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            color: var(--foreground);
            background: var(--background);
            font-family: \'Inter\', sans-serif;
            overflow-x: hidden;
            -webkit-font-smoothing: antialiased;
            background-image: radial-gradient(ellipse at 20% 50%, rgba(0,240,255,0.04) 0%, transparent 60%), radial-gradient(ellipse at 80% 20%, rgba(255,0,170,0.04) 0%, transparent 60%);
        }
        body::before {
            content: \'\';
            position: fixed; inset: 0;
            background-image: repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.06) 2px, rgba(0,0,0,0.06) 4px);
            pointer-events: none; z-index: 9999;
        }
        header {
            height: 60px; position: fixed; top: 0; left: 0; right: 0;
            background: rgba(5,5,8,0.9);
            backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
            z-index: 100; display: flex; align-items: center; padding: 0 20px;
            justify-content: space-between;
            border-bottom: 1px solid rgba(0,240,255,0.2);
            box-shadow: 0 1px 0 rgba(0,240,255,0.1), 0 4px 20px rgba(0,0,0,0.5);
        }
        .logo {
            display: flex; align-items: center; gap: 8px;
            font-family: \'Rajdhani\', sans-serif; font-size: 24px; font-weight: 700;
            color: white; text-decoration: none; letter-spacing: 2px;
            cursor: pointer; user-select: none; text-transform: uppercase;
        }
        .logo span {
            background: var(--gradient-primary);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
            filter: drop-shadow(0 0 8px rgba(0,240,255,0.8));
            animation: logoPulse 3s ease-in-out infinite;
        }
        @keyframes logoPulse {
            0%, 100% { filter: drop-shadow(0 0 8px rgba(0,240,255,0.8)); }
            50% { filter: drop-shadow(0 0 18px rgba(0,240,255,1)) drop-shadow(0 0 40px rgba(0,240,255,0.4)); }
        }
        .search-bar {
            display: flex; align-items: center;
            background: rgba(0,240,255,0.03); border: 1px solid rgba(0,240,255,0.2);
            border-radius: var(--radius-sm); overflow: hidden;
            max-width: 540px; width: 100%; margin: 0 16px;
            transition: var(--transition);
            clip-path: polygon(8px 0%, 100% 0%, calc(100% - 8px) 100%, 0% 100%);
        }
        .search-bar:focus-within { border-color: var(--primary); background: rgba(0,240,255,0.07); box-shadow: var(--glow-primary); }
        .search-bar input {
            flex: 1; background: transparent; border: none; padding: 10px 18px;
            color: var(--primary); font-size: 14px; outline: none;
            font-family: \'Rajdhani\', sans-serif; font-weight: 500; letter-spacing: 1px;
        }
        .search-bar input::placeholder { color: rgba(0,240,255,0.3); }
        .search-bar button {
            background: rgba(0,240,255,0.1); border: none;
            border-left: 1px solid rgba(0,240,255,0.2);
            padding: 10px 20px; cursor: pointer; color: var(--primary); font-size: 16px; transition: var(--transition);
        }
        .search-bar button:hover { background: rgba(0,240,255,0.2); }
        aside {
            width: 220px; position: fixed; top: 60px; left: 0; bottom: 0;
            background: rgba(5,5,8,0.97); overflow-y: auto; padding: 16px 10px;
            border-right: 1px solid rgba(0,240,255,0.15);
        }
        aside a {
            display: flex; align-items: center; gap: 12px; padding: 10px 14px;
            color: rgba(232,232,240,0.45); text-decoration: none;
            border-radius: var(--radius-sm); transition: var(--transition);
            font-size: 13px; font-weight: 600; cursor: pointer; margin-bottom: 2px;
            font-family: \'Rajdhani\', sans-serif; letter-spacing: 1.5px; text-transform: uppercase;
            position: relative; border: 1px solid transparent;
        }
        aside a::before {
            content: \'\'; position: absolute; left: 0; top: 0; bottom: 0; width: 2px;
            background: var(--primary); border-radius: 0 2px 2px 0;
            opacity: 0; transition: var(--transition); box-shadow: var(--glow-primary);
        }
        aside a:hover { background: rgba(0,240,255,0.05); color: var(--primary); border-color: rgba(0,240,255,0.15); }
        aside a:hover::before, aside a.active::before { opacity: 1; }
        aside a.active { background: rgba(0,240,255,0.08); color: var(--primary); border-color: rgba(0,240,255,0.25); }
        main { margin-top: 60px; margin-left: 220px; padding: 28px; min-height: calc(100vh - 60px); }
        .video-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; }
        .view-section { display: none; }
        .view-section.active { display: block; }
        .video-card {
            text-decoration: none; color: white; display: block;
            border-radius: var(--radius-md); transition: var(--transition); cursor: pointer;
            position: relative; border: 1px solid rgba(0,240,255,0.08);
            background: var(--card-bg); padding: 10px;
        }
        .video-card:hover { transform: translateY(-6px); border-color: rgba(0,240,255,0.35); box-shadow: var(--glow-primary), 0 20px 40px rgba(0,0,0,0.7); }
        .video-thumbnail { border-radius: var(--radius-sm); overflow: hidden; position: relative; aspect-ratio: 16/9; background: #030308; }
        .video-thumbnail img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.4s ease, filter 0.4s ease; filter: brightness(0.9) saturate(1.1); }
        .video-card:hover .video-thumbnail img { transform: scale(1.05); filter: brightness(1.1) saturate(1.4); }
        .video-duration {
            position: absolute; bottom: 8px; right: 8px;
            background: rgba(0,0,0,0.9); border: 1px solid rgba(0,240,255,0.3); color: var(--primary);
            padding: 2px 8px; border-radius: 3px; font-size: 11px; font-weight: 700; letter-spacing: 1px;
            font-family: \'Rajdhani\', sans-serif; box-shadow: 0 0 8px rgba(0,240,255,0.3);
        }
        .video-info { display: flex; gap: 12px; margin-top: 12px; }
        .video-avatar { width: 34px; height: 34px; min-width: 34px; border-radius: 4px; background: linear-gradient(135deg, #0d0d1a, #1a1a2e); overflow: hidden; border: 1px solid rgba(0,240,255,0.2); }
        .video-details { display: flex; flex-direction: column; gap: 4px; overflow: hidden; }
        .video-title { font-size: 13px; font-weight: 600; line-height: 1.4; display: -webkit-box; -webkit-line-clamp: 2; line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; color: #d0d0e8; font-family: \'Rajdhani\', sans-serif; letter-spacing: 0.5px; }
        .video-meta { font-size: 11px; color: rgba(0,240,255,0.45); line-height: 1.5; font-family: \'Rajdhani\', sans-serif; }
        .btn { padding: 10px 24px; border: none; border-radius: var(--radius-sm); cursor: pointer; font-weight: 700; font-size: 13px; font-family: \'Rajdhani\', sans-serif; letter-spacing: 2px; text-transform: uppercase; transition: var(--transition); clip-path: polygon(6px 0%, 100% 0%, calc(100% - 6px) 100%, 0% 100%); }
        .btn-primary { background: var(--gradient-primary); color: #000; box-shadow: var(--glow-primary); }
        .btn-primary:hover { box-shadow: 0 0 24px rgba(0,240,255,0.9), 0 0 60px rgba(0,240,255,0.4); transform: scale(1.04); }
        .btn-secondary { background: transparent; color: var(--primary); border: 1px solid rgba(0,240,255,0.4); }
        .btn-secondary:hover { background: rgba(0,240,255,0.1); box-shadow: var(--glow-primary); }
        .watch-container { display: flex; gap: 24px; }
        .player-column { flex: 1; min-width: 0; }
        .related-column { width: 370px; flex-shrink: 0; }
        @media (max-width: 1100px) { .watch-container { flex-direction: column; } .related-column { width: 100%; } }
        video { width: 100%; aspect-ratio: 16/9; background: #000; border-radius: var(--radius-md); border: 1px solid rgba(0,240,255,0.2); box-shadow: var(--glow-primary), 0 10px 40px rgba(0,0,0,0.7); }
        .related-card { display: flex; gap: 10px; margin-bottom: 10px; text-decoration: none; color: white; border-radius: var(--radius-sm); padding: 8px; transition: var(--transition); border: 1px solid transparent; background: rgba(0,240,255,0.02); }
        .related-card:hover { background: rgba(0,240,255,0.06); border-color: rgba(0,240,255,0.2); }
        .related-thumbnail { width: 155px; min-width: 155px; aspect-ratio: 16/9; border-radius: var(--radius-sm); overflow: hidden; position: relative; border: 1px solid rgba(0,240,255,0.15); }
        .related-thumbnail img { width: 100%; height: 100%; object-fit: cover; }
        .related-info h4 { font-size: 13px; font-weight: 600; line-height: 1.3; margin-bottom: 4px; font-family: \'Rajdhani\', sans-serif; }
        .loading-overlay { position: fixed; inset: 0; background: rgba(5,5,8,0.8); backdrop-filter: blur(6px); display: flex; justify-content: center; align-items: center; z-index: 200; }
        .spinner { width: 48px; height: 48px; border: 2px solid rgba(0,240,255,0.15); border-top: 2px solid #00f0ff; border-right: 2px solid #ff00aa; border-radius: 50%; animation: spin 0.7s linear infinite; box-shadow: var(--glow-primary); }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        .settings-section { background: var(--card-bg); padding: 24px; border-radius: var(--radius-md); margin-bottom: 20px; border: 1px solid rgba(0,240,255,0.1); position: relative; overflow: hidden; }
        .settings-section::before { content: \'\'; position: absolute; top: 0; left: 0; right: 0; height: 1px; background: var(--gradient-primary); opacity: 0.5; }
        .instance-list-item { display: flex; justify-content: space-between; padding: 10px 16px; background: rgba(0,240,255,0.03); border: 1px solid rgba(0,240,255,0.08); border-radius: var(--radius-sm); margin-bottom: 8px; align-items: center; transition: var(--transition); }
        .instance-list-item:hover { background: rgba(0,240,255,0.07); border-color: rgba(0,240,255,0.2); }
        @media (max-width: 768px) {
            aside { transform: translateX(-100%); transition: transform 0.3s; z-index: 99; }
            aside.open { transform: translateX(0); }
            main { margin-left: 0; padding: 20px 14px; }
        }
    </style>'''

result = re.sub(r'<style>.*?</style>', new_style, content, flags=re.DOTALL)

with open('Watatube.html', 'w', encoding='utf-8') as f:
    f.write(result)

print('Done')
