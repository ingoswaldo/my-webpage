# Oswaldo Montes — Portfolio

Personal portfolio website for software engineer Oswaldo Montes. It presents selected case studies and projects, career experience, technical skills, and contact links.

## Built with

- Vue 3 and Vite
- Vite SSG for static site generation
- Tailwind CSS 3
- VueUse
- OpenAI Codex (AI-assisted design and development)

## Getting started

Install dependencies and start the local development server:

```sh
npm install
npm run dev
```

Vite prints the local URL in the terminal.

## Available commands

| Command | Purpose |
| --- | --- |
| `npm run dev` | Start the development server. |
| `npm run build` | Generate the production site in `dist/`. |
| `npm run preview` | Preview the production build locally. Run the build first. |
| `npm run lint` | Run ESLint. This command uses `--fix` and may edit files. |
| `npm run format` | Format files under `src/` with Prettier. This command writes changes. |

## Project structure

```text
src/
  assets/              Stylesheets and project images
  components/          Shared Vue components
  data/                Portfolio, career, and case study content
  helpers/             Image, fetch, and navigation helpers
  views/                Page sections and home page components
  App.vue               Root Vue component
  main.js               App entry point and Vite SSG setup
public/                 Static files copied to the built site
index.html              Page metadata, analytics, and social preview data
vite.config.js          Vite and Vue configuration
tailwind.config.js      Tailwind CSS configuration
```

## Updating portfolio content

- Edit `src/data/portfolio.json` to update project titles, categories, and image filenames. The home page gallery currently displays the first six entries in this file.
- Edit `src/data/caseStudies.js` to update the featured case studies and their descriptions.
- Edit `src/data/jobs.json` to update career history.
- Add or replace project images in `src/assets/images/` and use the matching filename in the content data.
- Update page title, description, canonical URL, social preview metadata, and structured profile data in `index.html` when the public profile information changes.

## Search, accessibility, and external services

The page metadata in `index.html` includes a description, canonical URL, Open Graph and Twitter card fields, and Schema.org profile data. Components provide descriptive alternative text for project images and accessible labels for selected controls and sections. Keep these details accurate when changing page content.

The page loads Google Analytics and Google Fonts from Google. These services require network access in the browser.

## Production build

Run `npm run build` to generate the static production site in `dist/`. Run `npm run preview` to inspect that build locally. The repository does not specify a hosting provider or deployment workflow.
