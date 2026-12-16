/* Shared article registry + random-article logic for the Wikipedia.de clone */

// Paths are relative to the site root. Pages in /wiki/ prepend "../".
window.WIKI_ARTICLES = [
  { slug: "pommesgabel",                     title: "Pommesgabel" },
  { slug: "fliegendes-spaghettimonster",     title: "Fliegendes Spaghettimonster" },
  { slug: "arno-duebel",                     title: "Arno Dübel" },
  { slug: "bruegge",                         title: "Brügge" },
  { slug: "bunny-man",                       title: "Bunny Man" },
  { slug: "ventilatortod",                   title: "Ventilatortod" },
  { slug: "absurdistan",                     title: "Absurdistan" },
  { slug: "bielefeld-verschwoerung",         title: "Bielefeld-Verschwörung" },
  { slug: "liste-fiktionaler-tiere",         title: "Liste fiktionaler Tiere" },
  { slug: "mill-ends-park",                  title: "Mill Ends Park" },
  { slug: "allwissende-muellhalde",          title: "Allwissende Müllhalde" },
  { slug: "official-monster-raving-loony-party", title: "Official Monster Raving Loony Party" },
  { slug: "raufutter-verzehrende-grossvieheinheit", title: "Raufutter verzehrende Großvieheinheit" }
];

// prefix: "" when called from site root, "../" when called from inside /wiki/
window.wikiRandomUrl = function (prefix) {
  prefix = prefix || "";
  var list = window.WIKI_ARTICLES;
  var pick = list[Math.floor(Math.random() * list.length)];
  return prefix + "wiki/" + pick.slug + ".html";
};

window.wikiGoRandom = function (prefix) {
  window.location.href = window.wikiRandomUrl(prefix);
};
