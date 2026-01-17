# My blog

Visit at https://vichoreyes.cl/

Built with [Hugo](https://gohugo.io/). Theme is [water.css](https://watercss.kognise.dev/).

The rest of the readme is an AI reminder of useful commands, as I'm not a frequent user of Hugo.

## Directory Structure

```
blog/
├── content/          # Your markdown content
│   ├── _index.md     # Homepage config (title, etc.)
│   └── posts/        # Blog posts go here
├── layouts/          # HTML templates
│   ├── _default/
│   │   ├── baseof.html   # Base template (header, footer)
│   │   ├── list.html     # Lists of pages (e.g., /posts/)
│   │   └── single.html   # Individual post pages
│   ├── index.html        # Homepage (overrides list for root)
│   └── 404.html
├── static/           # Copied as-is to output
│   ├── images/
│   └── vendor/
├── hugo.toml         # Site configuration
└── public/           # Generated output (don't edit)
```

## Archetypes

`archetypes/` contains templates for new content. When you run:
```bash
hugo new posts/my-new-post.md
```
Hugo copies `archetypes/default.md` (or `archetypes/posts.md` if it exists) as the starting point. You can customize it to include your preferred frontmatter.

## Template Features

Templates use Go's `text/template` syntax:

- **Variables**: `{{ .Title }}`, `{{ .Content }}`, `{{ .Date }}`
- **Conditionals**: `{{ if .IsHome }}...{{ end }}`
- **Loops**: `{{ range .Pages }}...{{ end }}`
- **Filters**: `{{ .Date.Format "2006-01-02" }}` (Go uses this reference date)
- **Blocks**: `{{ define "main" }}` and `{{ block "main" . }}` for template inheritance

`baseof.html` defines the shell; other templates fill in the `"main"` block.

## Configuration (`hugo.toml`)

Key settings:

```toml
baseURL = 'https://vichoreyes.cl/'    # Your domain
title = "Vicho Reyes's Website"        # Site title

[permalinks]
posts = '/:filename/'                  # URL structure

[markup.goldmark.renderer]
unsafe = true                          # Allow raw HTML in markdown

summaryLength = 70                     # Words in auto-summary
```

Other useful options:
- `paginate = 10` - Posts per page in lists
- `enableRobotsTXT = true` - Generate robots.txt
- `[params]` - Custom variables accessible in templates as `.Site.Params.foo`

## Common Commands

```bash
hugo server           # Dev server at localhost:1313 (live reload)
hugo server -D        # Include drafts (draft: true in frontmatter)
hugo                  # Build to public/
hugo new posts/foo.md # Create new post from archetype
```

## Adding a New Post

1. Create `content/posts/my-post.md`
2. Add frontmatter:
   ```yaml
   ---
   title: My Post Title
   date: 2026-01-17
   ---
   ```
3. Write content below the `---`

The URL will be `/my-post/` (based on filename, per the permalink config).
