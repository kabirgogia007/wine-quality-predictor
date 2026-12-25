# Static deployment

In frontend, run `npm ci`, `npm test` and `npm run build`. Serve only the contents of dist. Relative asset paths and hash routes support subdirectories and direct links. On GitHub Pages, use the gh-pages branch root. Republish the build after changing the model or interface. Updating main alone does not update this static snapshot.

The optional Python API is independent. No backend URL or credential is required in the public build.
