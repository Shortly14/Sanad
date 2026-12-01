-- Sanad: delete ALL data (posts, questions, answers, buddies, share links, accounts, sessions).
-- Storage file rows are removed by the run script through the Storage API (that also deletes the files on disk).
-- One transaction: if anything fails, nothing is deleted. Tables an older database
-- doesn't have yet are skipped.
begin;
do $$
declare
  wanted text[] := array['listing_comments','forum_reply_votes','forum_replies','forum_posts','housing_listings','buddies',
    'share_clicks','share_links','app_sessions','otp_codes','otp_requests',
    'login_attempts','rate_limit_events','upload_tickets','app_users'];
  present text;
begin
  select string_agg(format('public.%I', t), ', ') into present
  from unnest(wanted) t where to_regclass('public.' || t) is not null;
  execute 'truncate table ' || present;
end $$;
commit;
