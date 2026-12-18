#!/usr/bin/env bash
# Setup completo do MuMercedes 3D na VPS (Ubuntu/Debian Linux)
# Configura Python venv, servico systemd 24/7, Nginx (porta 80 + WebSocket + gzip) e firewall seguro.
set -e

APP_DIR="$(cd "$(dirname "$0")/.." && pwd)"
DATA_DIR="/opt/mu-mercedes-data"
SSH_PORT="${SSH_PORT:-22022}"

echo "=== [1/5] Instalando pacotes (Python3, Nginx, UFW) ==="
export DEBIAN_FRONTEND=noninteractive
apt-get update -y
apt-get install -y python3 python3-venv python3-pip nginx ufw

echo "=== [2/5] Configurando ambiente Python em $APP_DIR ==="
mkdir -p "$DATA_DIR"
cd "$APP_DIR"
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
fi
.venv/bin/pip install --upgrade pip --quiet
.venv/bin/pip install -r requirements.txt --quiet

echo "=== [3/5] Criando servico systemd 24/7 (muweb) ==="
cat > /etc/systemd/system/muweb.service <<EOF
[Unit]
Description=MuMercedes 3D Multiplayer Server
After=network.target

[Service]
Type=simple
WorkingDirectory=$APP_DIR
Environment=MUWEB_HOST=127.0.0.1
Environment=MUWEB_PORT=8090
Environment=MUWEB_DB_PATH=$DATA_DIR/mu_web.db
Environment=MUWEB_EXP_RATE=12.0
Environment=MUWEB_DROP_RATE=0.42
Environment=MUWEB_ZEN_RATE=4.0
Environment=MUWEB_MAX_LEVEL=2000
Environment=MUWEB_RESET_LEVEL=0
ExecStart=$APP_DIR/.venv/bin/python $APP_DIR/server/main.py
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable muweb
systemctl restart muweb

echo "=== [4/5] Configurando Nginx (Porta 80 + WebSocket + Gzip para .bmd/.json) ==="
# Libera portas 80/443 caso Apache ou Caddy estejam rodando de algum uso anterior
for svc in apache2 caddy; do
    if systemctl is-active --quiet "$svc" 2>/dev/null; then
        systemctl stop "$svc"
        systemctl disable "$svc"
    fi
done
pkill -x caddy 2>/dev/null || true

cat > /etc/nginx/sites-available/muweb <<'EOF'
server {
    listen 80 default_server;
    listen [::]:80 default_server;
    server_name _;

    gzip on;
    gzip_vary on;
    gzip_min_length 1024;
    gzip_comp_level 5;
    gzip_types text/plain text/css application/javascript application/json application/octet-stream image/svg+xml;

    location /ws {
        proxy_pass http://127.0.0.1:8090/ws;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_read_timeout 3600s;
        proxy_send_timeout 3600s;
    }

    location /assets/ {
        proxy_pass http://127.0.0.1:8090/assets/;
        proxy_set_header Host $host;
        expires 7d;
        add_header Cache-Control "public, max-age=604800";
    }

    location / {
        proxy_pass http://127.0.0.1:8090;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
EOF

rm -f /etc/nginx/sites-enabled/default
ln -sf /etc/nginx/sites-available/muweb /etc/nginx/sites-enabled/muweb
nginx -t
systemctl enable nginx
systemctl restart nginx

echo "=== [5/5] Configurando Firewall (mantendo SSH na porta $SSH_PORT aberto!) ==="
ufw allow "$SSH_PORT"/tcp
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable || true

echo ""
echo "=========================================================="
echo "  MuMercedes 3D ONLINE NA VPS!"
echo "  Link para jogar com amigos: http://143.95.5.203"
echo "  Banco persistente: $DATA_DIR/mu_web.db"
echo "  Ver logs: journalctl -u muweb -f"
echo "=========================================================="
