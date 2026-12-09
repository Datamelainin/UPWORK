#!/usr/bin/env bash
# Put the esmt_library demo online, on a Linux server with Docker.
#
#   ./deploy.sh          first install, or update the module after a git pull
#   ./deploy.sh reset    delete the demo database and create a clean one
#
# The first run asks for the domain name and creates .env with random
# passwords. Keep .env secret: it is in .gitignore.
set -euo pipefail
cd "$(dirname "$0")"

DB=demo
compose() { docker compose "$@"; }

command -v docker >/dev/null || {
  echo "Docker is not installed. Install it with:  curl -fsSL https://get.docker.com | sh"
  exit 1
}

# 1. Domain and secrets, created once ------------------------------------
if [ ! -f .env ]; then
  ip=$(curl -fsS --max-time 5 https://api.ipify.org || hostname -I | awk '{print $1}')
  default_domain="${ip//./-}.sslip.io"
  read -rp "Domain name for the demo [$default_domain]: " domain
  domain=${domain:-$default_domain}
  umask 077
  cat > .env <<EOF
DOMAIN=$domain
POSTGRES_PASSWORD=$(openssl rand -hex 16)
MASTER_PASSWORD=$(openssl rand -hex 16)
ADMIN_PASSWORD=$(openssl rand -hex 8)
EOF
  echo "Created .env"
fi
set -a; . ./.env; set +a

# 2. Odoo configuration ---------------------------------------------------
umask 077
sed "s/__MASTER_PASSWORD__/$MASTER_PASSWORD/" odoo.conf.template > odoo.conf
chmod 644 odoo.conf   # the odoo user inside the container must read it

compose pull --quiet
compose up -d --wait db

if [ "${1:-}" = "reset" ]; then
  echo "Deleting the demo database..."
  compose stop odoo
  compose exec -T db dropdb -U odoo --if-exists "$DB"
  compose run --rm -T --entrypoint rm odoo -rf "/var/lib/odoo/filestore/$DB"
fi

exists=$(compose exec -T db psql -U odoo -d postgres -Atc "select 1 from pg_database where datname='$DB'")

if [ "$exists" != "1" ]; then
  # 3. New database: module + demo data + extra demo data ------------------
  echo "Creating the demo database (2-3 minutes)..."
  compose run --rm -T odoo odoo -d "$DB" -i esmt_library --with-demo \
    --load-language=fr_FR --stop-after-init --no-http
  compose run --rm -T odoo odoo shell -d "$DB" --no-http < seed_demo.py
  compose run --rm -T -e ADMIN_PASSWORD odoo odoo shell -d "$DB" --no-http <<'PY'
import os
admin = env.ref('base.user_admin')
admin.password = os.environ['ADMIN_PASSWORD']
users = admin | env['res.users'].search([('login', 'in', ('bibliothecaire', 'etudiant'))])
users.write({'lang': 'fr_FR', 'tz': 'Africa/Dakar'})
env.company.name = 'ESMT Dakar'
env.cr.commit()
print("demo users ready")
PY
else
  # 4. Existing database: update the module --------------------------------
  echo "Updating the module..."
  compose run --rm -T odoo odoo -d "$DB" -u esmt_library --stop-after-init --no-http
fi

compose up -d
compose restart odoo   # load the new module code and odoo.conf

cat <<EOF

Done. The demo is online (HTTPS can take one minute the first time):

  https://$DOMAIN

  Librarian : bibliothecaire / bibliothecaire
  Student   : etudiant / etudiant
  Admin     : admin / (see ADMIN_PASSWORD in deploy/.env, keep it private)
EOF
