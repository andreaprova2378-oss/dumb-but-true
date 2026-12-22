"""Does a script sound like Rick or like all our others? usage: python3 agents/misura_copione.py name/script.txt ...
Rick (openings of 5 stories, 673 words, 22/12): 12.7 words a sentence, 15% short ones, 42% long ones, no "!", 43% of sentences joined by but/so/until/then/while/because."""
import re, sys, os
J = r"\b(but|so|until|then|while|because|except|yet|when|before|after)\b"
def m(t):
    S = [x for x in re.split(r"(?<=[.!?])[\"”]?\s+", re.sub(r"\.\.\.", ",", t.strip())) if re.search(r"\w", x)]; w = [len(x.split()) for x in S]; n = len(S)
    return dict(frasi=n, parole=sum(w), media=sum(w) / n, corte=100 * sum(x <= 4 for x in w) / n, lunghe=100 * sum(x >= 15 for x in w) / n, esclam=100 * t.count("!") / n, legate=100 * sum(bool(re.search(J, x, re.I)) for x in S) / n)
TIC = {"And the X?": r"\bAnd the [^.!?]{2,30}\?", "No X. No Y.": r"\bNo \w+[.!] No \w+", "morale 'So if/next time'": r"\bSo (if|the next time)\b[^.]*", "as the story/legend goes": r"as the (story|legend) goes|the legend", "One problem": r"[Oo]ne (small |tiny )?problem", "They X. They Y. They Z.": r"(They [^.!?]+[.!] ){3}|(He had [^.!?]+[.!] ){2}", "anno all'inizio": r"^[^.]{0,40}\b1[5-9]\d\d"}
def show(name, t): r = m(t); print(f"{name[:18]:18}" + "".join(f"{r[k]:8.0f}" if k != "media" else f"{r[k]:8.1f}" for k in r) + "  " + ", ".join(k for k, p in TIC.items() if re.search(p, t)))
if __name__ == "__main__":
    print(" " * 18 + "".join(f"{k:>8}" for k in ("frasi", "parole", "media", "corte%", "lunghe%", "!%", "legate%")) + "  tic")
    for p in sys.argv[1:]: show(os.path.basename(os.path.dirname(os.path.abspath(p))) or p, open(p).read())
