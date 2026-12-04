# portfolio-site

Portfolio site for **Amoako Benedict Acheampong**.

**Live:** https://benedictamoako.vercel.app/ (deployed on Vercel — redeploy after
pushing changes to `site/`).

## Deploying the site

The site is a single static file. Easiest options:

- **GitHub Pages**: create a repo (e.g. `primeyloa.github.io` or `portfolio`),
  push the contents of `site/` to the default branch, enable Pages.
- Any static host (Netlify, Vercel, Cloudflare Pages): drag-and-drop `site/`.

## Editing content

- **Site:** everything lives in `site/index.html` (a bento-grid page: hero,
  experience, projects with filters, research, education, community, contact).
  The download buttons serve PDFs from `site/files/`.
- **Resume & CV:** all facts live once in `resume/content.py`. Role-tailored
  one-page resumes are defined in `content.ROLES`.

```bash
cd resume
pip install reportlab pypdf
python3 build_all.py   # builds 6 resumes + CV, runs ATS text checks, copies PDFs to site/files/
```

`build_all.py` fails if a resume goes past one page, or if the extracted text
is missing contact details or contains leftover markup.

## Notes

- Profile photo (hero tile): `site/images/photo_2026-09-03_10-31-32.jpg`.
- Phone/email used across documents: amoakoben40@gmail.com · +233 50 572 2027.
- Socials: GitHub primeyloa · LinkedIn amoakoben · X @yloa_nyame · Substack yloa.substack.com.
