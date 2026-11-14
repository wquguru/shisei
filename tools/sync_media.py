#!/usr/bin/env python3
"""Upload site-media/ (built by build_site.py --public --media URL) to the image host, an R2 bucket served at
https://shisei-media.indaloop.app (docs/DESIGN.md, 图片站). Deploying is a human's call (AGENTS.md §8).

rclone sync compares checksums, so a run uploads only the pictures that changed and deletes the ones the build no
longer lists (a view that lost its QC pass). R2 has no _headers file: Cache-Control goes on each object at upload.
Image names stay the same when a view is redrawn, so a week plus background revalidation, not immutable.

Usage: python3 -I tools/sync_media.py [--remote r2:shisei-media] [--dry-run]
Setup once: brew install rclone; `rclone config` an S3 remote named r2 (provider Cloudflare, an R2 API token's keys,
endpoint https://<account id>.r2.cloudflarestorage.com); bucket CORS as in docs/DESIGN.md.
"""
import argparse, os, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = "Cache-Control: public, max-age=604800, stale-while-revalidate=86400"
# A sync deletes what the source lacks: refuse a source that looks half-built rather than empty the bucket.
MIN_FILES = 10000


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(ROOT / "site-media"))
    ap.add_argument("--remote", default=os.environ.get("SHISEI_MEDIA_REMOTE", "r2:shisei-media"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    src = pathlib.Path(args.src)
    if not shutil.which("rclone"):
        sys.exit("rclone not found: brew install rclone, then configure the r2 remote (see this file's docstring)")
    n = sum(1 for f in src.rglob("*") if f.is_file()) if src.is_dir() else 0
    if n < MIN_FILES:
        sys.exit(f"{src} has {n} files; build it first: build_site.py --public --media https://shisei-media.indaloop.app/")
    print(f"syncing {n} files from {src} to {args.remote}")
    cmd = ["rclone", "sync", f"{src}/", args.remote, "--checksum", "--fast-list", "--transfers", "32",
           "--header-upload", CACHE, "--stats-one-line", "--stats", "10s"] + (["--dry-run"] if args.dry_run else [])
    sys.exit(subprocess.run(cmd).returncode)


if __name__ == "__main__":
    main()
