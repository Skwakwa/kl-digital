# KL Digital

Web design, AI automation and digital services for businesses in Polokwane and Limpopo, South Africa.

**Live site:** [www.kldigital.co.za](https://www.kldigital.co.za)

![GitHub repo size](https://img.shields.io/github/repo-size/Skwakwa/kl-digital?color=gold)
![GitHub top language](https://img.shields.io/github/languages/top/Skwakwa/kl-digital?color=blue)
![GitHub last commit](https://img.shields.io/github/last-commit/Skwakwa/kl-digital?color=green)

---

## Services

| Service | Page |
|---------|------|
| Web Development: fast, responsive, SEO-ready websites | [`services/web-development.html`](services/web-development.html) |
| AI & Digital Automation: chatbots and booking assistants | [`services/ai-automation.html`](services/ai-automation.html) |
| Dashboard Analytics: custom data dashboards | [`services/dashboard-analytics.html`](services/dashboard-analytics.html) |
| Custom QR Codes: branded codes for web, WhatsApp, menus and payments | [`services/qr-code.html`](services/qr-code.html) |
| Graphic Design: logos, flyers, business cards, posters | [`services/graphic-design.html`](services/graphic-design.html) |
| CMS Integrations: WordPress, Shopify, Wix and custom systems | [`services/cms-integrations.html`](services/cms-integrations.html) |
| Computer & Laptop Repairs: IT support and optimisation | [`services/tech-support.html`](services/tech-support.html) |

## Portfolio and live demos

| Project | Type | Link |
|---------|------|------|
| K&L Foundation | Charity website | [kandlfoundation.com](https://kandlfoundation.com) |
| AI Business Demos | AI assistants | [Demo hub](https://www.kldigital.co.za/demos/index.html) |
| AI Salon Booking Assistant | WhatsApp booking demo | [Try it](https://www.kldigital.co.za/demos/ai-salon-demo.html) |
| Custom QR Codes | Branding | [Service page](https://www.kldigital.co.za/services/qr-code.html) |

Industry demos: [restaurant](demos/restaurant.html), [spaza shop](demos/spaza.html), [tutoring centre](demos/school.html), [church](demos/church.html), [salon](demos/salon.html).

---

## Project structure

```
.
├── index.html            Homepage
├── portfolio.html        Portfolio page
├── style.css             Shared design system (loaded by every page)
├── assets/
│   ├── index.css         Homepage-only styles (loaded after style.css)
│   └── ...               Images
├── services/             One page per service
├── demos/                AI demo hub plus industry demos and the AI salon demo
├── sitemap.xml
├── robots.txt
├── CNAME                 Custom domain for GitHub Pages
└── .nojekyll             Serve files as-is (no Jekyll processing)
```

Pages load `style.css` first, then add their own page-specific rules (`assets/index.css` for the homepage, a small inline `<style>` block elsewhere).

## Running locally

This is a plain static site with no build step. From the project folder:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Use a local server rather than opening the files directly, because the pages use root-relative links such as `/services/...` and `/favicon.png`.

## Deployment

Hosted on **GitHub Pages** from the `main` branch. Pushing to `main` publishes the site, and the `CNAME` file points it at `www.kldigital.co.za`. When you add a page, add it to `sitemap.xml` too.

---

## Contact

- Email: [kldigital.active@gmail.com](mailto:kldigital.active@gmail.com)
- WhatsApp: [+27 65 877 2518](https://wa.me/27658772518)
- LinkedIn: [Kwena Mokoti](https://www.linkedin.com/in/kwenamokoti)

Built by **Kwena Mokoti**, Polokwane, South Africa.
