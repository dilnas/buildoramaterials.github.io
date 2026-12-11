// mutool run redact-words.js <in.pdf> <out.pdf> <word> <page,page,...>
// Removes every occurrence of <word> (text only; graphics stay) on the listed 1-based pages.
// Used by build-catalogue-submittal.py to drop a former partner mark printed inside the maker's text.
var a = scriptArgs, doc = new PDFDocument(a[0]), word = a[2], pages = a[3].split(",");
for (var k = 0; k < pages.length; k++) {
  var page = doc.loadPage(parseInt(pages[k]) - 1), hits = page.toStructuredText("preserve-whitespace").search(word);
  for (var h = 0; h < hits.length; h++) {
    for (var q = 0; q < hits[h].length; q++) {
      var r = hits[h][q], an = page.createAnnotation("Redact");
      an.setRect([Math.min(r[0], r[4]), Math.min(r[1], r[3]), Math.max(r[2], r[6]), Math.max(r[5], r[7])]);
      an.update();
    }
  }
  page.applyRedactions(false, 0);
}
doc.save(a[1], "garbage,compress");
