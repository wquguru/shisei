#!/usr/bin/env python3
"""Upload site-media/ (built by build_site.py --public --media URL) to the image host, an R2 bucket served at
https://shisei-media.indaloop.app (docs/DESIGN.md, 图片站). Deploying is a human's call (AGENTS.md §8).

rclone sync compares checksums, so a run uploads only the pictures that changed and deletes the ones the build no
longer lists (a view that lost its QC pass). R2 has no _headers file: Cache-Control goes on each object at upload.
Image names stay the same when a view is redrawn, so a week plus background revalidation, not immutable.

Usage: python3 -I tools/sync_media.py [--remote REMOTE:BUCKET] [--dry-run]
Setup once: brew install rclone; an R2 API token (Object Read & Write, this bucket only) whose keys are in the
environment as CF_R2_SHISEI_ACCESS_KEY_ID and CF_R2_SHISEI_SECRET_ACCESS_KEY (e.g. ~/.zshenv). The script hands them to
rclone as an environment-only remote, so they are never written to rclone.conf. Bucket CORS as in docs/DESIGN.md.
"""
import argparse, os, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# The Cloudflare account that holds the bucket (not a secret: it is in every R2 endpoint URL).
ENDPOINT = os.environ.get("SHISEI_R2_ENDPOINT", "https://a7a0a6a2b0e7a5eea713ac6fb1e2d308.r2.cloudflarestorage.com")
CACHE = "Cache-Control: public, max-age=604800, stale-while-revalidate=86400"
# A sync deletes what the source lacks: refuse a source that looks half-built rather than empty the bucket.
MIN_FILES = 10000


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(ROOT / "site-media"))
    ap.add_argument("--remote", default=os.environ.get("SHISEI_MEDIA_REMOTE", "shiseir2:shisei-media"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    src = pathlib.Path(args.src)
    if not shutil.which("rclone"):
        sys.exit("rclone not found: brew install rclone (keys: see this file's docstring)")
    n = sum(1 for f in src.rglob("*") if f.is_file()) if src.is_dir() else 0
    if n < MIN_FILES:
        sys.exit(f"{src} has {n} files; build it first: build_site.py --public --media https://shisei-media.indaloop.app/")
    env = dict(os.environ)
    key, secret = os.environ.get("CF_R2_SHISEI_ACCESS_KEY_ID"), os.environ.get("CF_R2_SHISEI_SECRET_ACCESS_KEY")
    if args.remote.startswith("shiseir2:"):
        if not (key and secret):
            sys.exit("CF_R2_SHISEI_ACCESS_KEY_ID / CF_R2_SHISEI_SECRET_ACCESS_KEY are not set")
        env.update(RCLONE_CONFIG_SHISEIR2_TYPE="s3", RCLONE_CONFIG_SHISEIR2_PROVIDER="Cloudflare",
                   RCLONE_CONFIG_SHISEIR2_ACCESS_KEY_ID=key, RCLONE_CONFIG_SHISEIR2_SECRET_ACCESS_KEY=secret,
                   RCLONE_CONFIG_SHISEIR2_ENDPOINT=ENDPOINT, RCLONE_CONFIG_SHISEIR2_ACL="private",
                   # A token scoped to one bucket may not list or create buckets.
                   RCLONE_CONFIG_SHISEIR2_NO_CHECK_BUCKET="true")
    print(f"syncing {n} files from {src} to {args.remote}")
    cmd = ["rclone", "sync", f"{src}/", args.remote, "--checksum", "--fast-list", "--transfers", "32",
           "--header-upload", CACHE, "--stats-one-line", "--stats", "10s"] + (["--dry-run"] if args.dry_run else [])
    sys.exit(subprocess.run(cmd, env=env).returncode)


if __name__ == "__main__":
    main()
