# Preview site builder

- `site_page.py`: the bright photo-walkthrough page template (`page(business_dict)`).
- `build_site.py`: example business data (A2B, Slades Florist, UBeauty Clinic) and `build(slug)`. Copy one entry, fill in the new business's real details, put its photos in `sites/<slug>/img/`, and build.
- `test_sites.py`: Playwright check at desktop and phone width (edit the paths and slugs inside).

Not served: Cloudflare only serves the `sites/` folder.
