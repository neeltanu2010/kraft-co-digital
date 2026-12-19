# Kraft & Co Digital by Financify

Landing page (`index.html`) and three demo websites:
- `dental-clinic-demo.html`
- `salon-demo.html`
- `cafe-demo.html`

Each page is one self-contained HTML file. Change a shop's details in the `CONFIG` block at the top, plus the `<title>` and description tags under it.

`build/` holds the template that generates the three demos (`python3 build/build.py`). Hosting: Cloudflare Pages, no build command, output folder `/`.
