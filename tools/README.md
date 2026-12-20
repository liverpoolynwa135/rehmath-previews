# Preview site builder

- `site_page.py`: the bright photo-walkthrough page template (`page(business_dict)`).
- `build_site.py`: example business data (A2B, Slades Florist, UBeauty Clinic) and `build(slug)`. Copy one entry, fill in the new business's real details, put its photos in `sites/<slug>/img/`, and build.
- `test_sites.py`: Playwright check at desktop and phone width (edit the paths and slugs inside).

Not served: Cloudflare only serves the `sites/` folder.
- `enhance_photos.py`: AI-enhances every photo before publishing (FSRCNN x2 super-resolution from tools/FSRCNN_x2.pb, then light denoise, local contrast, sharpening and a touch of brightness). Needs `pip install "opencv-contrib-python-headless<5"`. Run `python3 tools/enhance_photos.py sites/<slug>/img/*.jpg`, then delete the `*.orig.jpg` backups it leaves (never publish them).
