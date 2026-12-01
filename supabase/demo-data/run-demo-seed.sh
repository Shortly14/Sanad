#!/usr/bin/env bash
# Sanad: back up, delete ALL data, then load the demo data.
# Run on the Linux Mint PC from this folder:   bash run-demo-seed.sh [whatsapp_number]
# whatsapp_number (digits only, e.g. 9665XXXXXXXX) is put on every demo room, buddy and
# open-to-work member. Default 966500000000 is a placeholder.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
demo_wa="${1:-966500000000}"
supa="$HOME/sanad-supabase"
api="http://localhost:8000"
stamp="$(date +%F-%H%M)"
db() { docker exec -i supabase-db psql -U postgres -d postgres -v ON_ERROR_STOP=1 "$@"; }

[[ "$demo_wa" =~ ^[0-9]{8,15}$ ]] || { echo "whatsapp number must be digits only"; exit 1; }
service_key="$(grep -E '^SERVICE_ROLE_KEY=' "$supa/.env" | cut -d= -f2- | tr -d '"')"
[ -n "$service_key" ] || { echo "SERVICE_ROLE_KEY not found in $supa/.env"; exit 1; }

# The demo data needs the current schema.sql (comments, optional room columns).
[ "$(db -At -c "select to_regclass('public.listing_comments') is not null")" = "t" ] || {
  echo "This database is older than schema.sql (no listing_comments table)."
  echo "Run schema.sql first:  docker exec -i supabase-db psql -U postgres -d postgres < ~/Sanad/schema.sql"
  exit 1
}

echo "== 1. Backup"
mkdir -p "$HOME/backups"
docker exec supabase-db pg_dumpall -U postgres > "$HOME/backups/before-demo-$stamp.sql"
docker exec supabase-storage sh -c 'tar czf - -C "${FILE_STORAGE_BACKEND_PATH:-/var/lib/storage}" .' > "$HOME/backups/storage-before-demo-$stamp.tgz"
ls -lh "$HOME/backups/before-demo-$stamp.sql" "$HOME/backups/storage-before-demo-$stamp.tgz"
[ -s "$HOME/backups/before-demo-$stamp.sql" ] && [ -s "$HOME/backups/storage-before-demo-$stamp.tgz" ] || { echo "backup is empty, stopping"; exit 1; }

echo "== 2. Counts before"
db -c "select 'rooms+tips' what, count(*) from housing_listings union all select 'questions', count(*) from forum_posts union all select 'answers', count(*) from forum_replies union all select 'buddies', count(*) from buddies union all select 'accounts', count(*) from app_users union all select 'files', count(*) from storage.objects where bucket_id in ('listing-videos','post-images');"

echo "== 3. Delete uploaded files (Storage API removes the row and the file on disk)"
for bucket in listing-videos post-images; do
  while :; do
    names="$(db -At -c "select coalesce(json_agg(name), '[]') from (select name from storage.objects where bucket_id = '$bucket' limit 200) x;")"
    [ "$names" = "[]" ] && break
    curl -fsS -X DELETE "$api/storage/v1/object/$bucket" -H "apikey: $service_key" -H "Authorization: Bearer $service_key" \
      -H "Content-Type: application/json" -d "{\"prefixes\": $names}" > /dev/null
  done
  echo "$bucket emptied"
done

echo "== 4. Delete all rows"
db < "$here/wipe.sql"

echo "== 5. Upload demo photos"
n=0
for f in "$here"/photos/*.jpg; do
  curl -fsS -X POST "$api/storage/v1/object/post-images/$(basename "$f")" -H "apikey: $service_key" -H "Authorization: Bearer $service_key" \
    -H "Content-Type: image/jpeg" -H "x-upsert: true" --data-binary "@$f" > /dev/null
  n=$((n+1))
done
echo "$n photos uploaded"
n=0
for f in "$here"/videos/*.mp4; do
  [ -e "$f" ] || continue
  curl -fsS -X POST "$api/storage/v1/object/listing-videos/$(basename "$f")" -H "apikey: $service_key" -H "Authorization: Bearer $service_key" \
    -H "Content-Type: video/mp4" -H "x-upsert: true" --data-binary "@$f" > /dev/null
  n=$((n+1))
done
echo "$n videos uploaded"
# The site allows 100 uploads per hour in total; don't let the demo photos use that up.
db -c "update storage.objects set created_at = now() - interval '2 hours' where bucket_id in ('post-images', 'listing-videos') and name like 'demo-%';"

echo "== 6. Load demo data"
db -v demo_wa="$demo_wa" < "$here/demo-seed.sql"

echo "== 7. Counts after"
db -c "select 'rooms' what, count(*) from housing_listings where post_type='housing' union all select 'tips', count(*) from housing_listings where post_type='guide' union all select 'questions', count(*) from forum_posts union all select 'answers', count(*) from forum_replies union all select 'buddies', count(*) from buddies union all select 'accounts', count(*) from app_users union all select 'comments', count(*) from listing_comments union all select 'photos', count(*) from storage.objects where bucket_id='post-images' union all select 'videos', count(*) from storage.objects where bucket_id='listing-videos';"
echo "Done. Backups: ~/backups/before-demo-$stamp.sql and ~/backups/storage-before-demo-$stamp.tgz"
