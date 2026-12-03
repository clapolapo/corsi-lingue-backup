import pypdf, json, sys
r = pypdf.PdfReader(sys.argv[1]); keys = ["toc", "intro", "L0"] + [f"L{n}" for n in range(1, 41)] + ["appA", "appB", "appC", "appD"]
def walk(o, depth, acc):
    for x in o:
        if isinstance(x, list): walk(x, depth + 1, acc)
        else: acc.append((depth, x.title, r.get_destination_page_number(x) + 1))
acc = []; walk(r.outline, 0, acc)
h2 = [a for a in acc if a[0] == 1]
assert len(h2) == len(keys), (len(h2), [a[1] for a in h2][:5])
toc = {k: a[2] for k, a in zip(keys, h2)}
json.dump(toc, open(sys.argv[2], "w")); print("pages:", len(r.pages), "| L1 p.", toc["L1"], "| L40 p.", toc["L40"], "| appC p.", toc["appC"])
