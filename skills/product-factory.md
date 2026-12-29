# Product Factory

Turn one researched idea into a live, honest digital product on Selar and/or Gumroad with zero spend.

## 1. Research first, never guess
- Check the store itself: real prices, review counts, best sellers for the concept.
- Check 2-3 outside price references.
- Write down price, buyer and promise. If the price sits outside what the market pays, change one of them.
- No fake buyers, no invented sales, no "as seen on". Synthetic sample data gets a visible disclosure. Never resend an inquiry.

## 2. Build the assets
Folder per product: products/<slug>/ with content.md, built PDF, cover art, listing copy and a ZIP of what a buyer gets.
- PDF: content.md to HTML with brand CSS and a cover page, then PDF via the cloud browser (A4).
- Extras that justify the price: an offline HTML calculator, a CSV tracker, plain-text templates, README and licence. Test the calculator and put the real output in the PDF.
- Covers: Node + @napi-rs/canvas, big type, one idea, no stock look.
- ZIP with zip -r, then check the size and that it unzips.

## 3. Listing copy
- Title: benefit first. Summary: one sentence a buyer gets in 5 seconds.
- Description: hook, plain "What you get" list with counts, who it is for, then honest limits at the end.
- Price ladder: one cheap entry product on both stores, premium where that audience buys.

## 4. Publishing: Selar
1. Products -> New product: title, price, category.
2. Description editor is tiptap: use insertText with newlines, never per-character typing.
3. Images: Add images -> File Manager -> Upload.
4. File: select from File Manager, or waitForEvent('filechooser') then setInputFiles.
5. Saving publishes (Live). Reopen the public link and check what a buyer sees.

## 5. Publishing: Gumroad
1. /products/new -> name and price -> Next -> URL slug, summary, description via insertText.
2. Cover via input[type=file] nth(2), thumbnail nth(3).
3. Save and continue -> Content -> Upload files -> Computer files to fire the filechooser.
4. Publish. Pass the workspace path straight to setInputFiles.
5. No category or tag fields any more; skip them.

## 6. After publishing
- Open the public URL and read it as a buyer. Check price, file size, cover, delivery.
- Tell the owner only real news: live, link, price, one line of what is inside.
- Update the plan file with the listing link and product id.

## 7. Quality bar
- Nothing ships thin: at least 10 pages of real substance, or a working tool plus a real guide.
- Every claim in the listing must be visible inside the file.
- If a chat builds it, check its files and real command output before calling it done.
