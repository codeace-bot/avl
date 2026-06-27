# AVL Website

The Ashoka AVL Solutions marketing website packaged as a Frappe custom app and
served as the **website home page** of a Frappe/ERPNext site.

- The page markup lives at `avl_website/www/home.html` (route `/home`).
- All static assets (CSS, JS, images, video, audio) live in
  `avl_website/public/avl/` and are served from `/assets/avl_website/avl/...`.
- `hooks.py` sets `home_page = "home"`, so `/` serves the landing page.

## Install

```bash
# from your bench directory
bench get-app /path/to/avl_website          # or a git URL
bench --site <your-site> install-app avl_website
bench --site <your-site> clear-cache
bench build --app avl_website
```

## Make it the home page

`hooks.py` already points the website home page at `/home`. If `/` still shows
the default page, it is because **Website Settings → Home Page** overrides the
hook. Open Website Settings and set **Home Page** to `home` (or clear it to fall
back to the hook), then:

```bash
bench --site <your-site> clear-cache
```

Visit `https://<your-site>/` — the AVL site should load. It is also always
available directly at `https://<your-site>/home`.

## Updating the static content

Replace files under `avl_website/public/avl/` and edit
`avl_website/www/home.html`. Asset URLs inside `home.html` are absolute
(`/assets/avl_website/avl/...`); the bundled `main.css` uses paths relative to
itself, so it needs no changes. After any change run `bench build` and
`bench clear-cache`.

## License

MIT
