// mutool run redact-band.js <in.pdf> <out.pdf> <y0> <y1>
// Removes all text in the full-width band y0..y1 (top-left coordinates, points) on every page; graphics and images stay.
// Used by build-catalogue-submittal.py to drop the maker's footer text (former partner mark, old page number).
var a = scriptArgs, doc = new PDFDocument(a[0]), y0 = parseFloat(a[2]), y1 = parseFloat(a[3]);
for (var i = 0; i < doc.countPages(); i++) {
  var page = doc.loadPage(i), b = page.getBounds(), an = page.createAnnotation("Redact");
  an.setRect([b[0], y0, b[2], y1]);
  an.update();
  page.applyRedactions(false, 0);
}
doc.save(a[1], "garbage,compress");
