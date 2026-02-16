module.exports = {
  title: "技術書テンプレート", // populated into `publication.json`, default to `title` of the first entry or `name` in `package.json`.
  author: "こぴぺたん <c_a_p_engineer>", // default to `author` in `package.json` or undefined.
  language: "ja", // default to undefined.
  size: "JIS-B5", // paper size.
  // @vivliostyle/theme-bunko
  theme: "manuscripts/themes/theme-techbook-dojin", // .css or local dir or npm package. default to undefined.
  entry: [
    'sample.md',
  ], // `entry` can be `string` or `object` if there's only single markdown file.
  entryContext: './manuscripts',
  output: [
    "./book.pdf", // the output format will be inferred from the name.
    {
      path: "./book",
      format: "webpub",
    },
  ],
  workspaceDir: '.vivliostyle', // directory which is saved intermediate files.
};
