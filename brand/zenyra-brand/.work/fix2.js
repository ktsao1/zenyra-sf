const fs=require("fs");const b=JSON.parse(fs.readFileSync("brand.json"));
b.colour.palette.find(c=>c.name==="Paper").share=45;
if(!b.colour.palette.find(c=>c.name==="Sand"))b.colour.palette.push({name:"Sand",hex:"#d9c6a3",role:"support",share:5,use:"the one warm note: grounds behind cards and posts, never text"});
b.colour.pairs.push({fg:"#0b4241",bg:"#d9c6a3",use:"text"});
b.imagery.idea="Ming dynasty ink landscapes, printed as teal ink on paper: the paper stays paper, the ink goes teal. The leaf-line pattern belongs to membership only.";
b.imagery.rule="Paper stays paper, ink goes teal, the 悠 seal appears once. The leaf-line pattern appears only on membership cards and member pages.";
b.review.blind={asked:"What kind of business is this? Who is it for? Three words for its character. What would you expect to pay, compared with its competitors? What is the one thing you remember? Does anything look generic or machine-made?",
 answers:"Round 1: a Chinese head spa on Noriega St with tiered membership, for Chinese-speaking locals with English speakers invited; serene, literate, unhurried; similar to or above boutique head spas; remembered the teal ink landscape with 悠然见南山 and the 悠 seal. Called generic: the flat-teal landscape (looked AI-made), the fanned card mockup with clipped cards and shadows, a single-hue palette, the default serif and sans pairing, the busy leaf monogram at small sizes.",
 matched:true,
 changes:"Landscape re-treated as teal ink on paper; cards laid out flat in a grid with no shadows; Sand added as one warm note. Type kept (the site's current faces, per the stay-close brief). Logo is fixed by the client."};
b.review.accepted=["Logo files embed the client PNG: no vector exists and the mark may not be redrawn. These FAILs stand until the client supplies a vector file."];
fs.writeFileSync("brand.json",JSON.stringify(b,null,1));
