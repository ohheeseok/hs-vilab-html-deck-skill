/* overview_d1 — generating a response vs scoring it, four stops after the opening picture.
   Storyboard (one event per beat; the slide opens still on beat 0):
   0  Generation starts (Fig. 2 left): prompt q, then a completion that is all mask. Row A only.
   1  Iterative unmasking fills o (App. D): blocks left to right, two cells per step, eight steps for
      sixteen illustrative cells; the label "블록 순서로 한 스텝에 두 칸 · f_θ 8회" comes with the first
      step. One event: a cascade of the same change.
   2  The scoring input (Fig. 2 middle, Sec. 3.1): row B drops in under row A — the stored o is
      masked again in full, and two of the eight prompt cells are masked (q′, p_mask), labelled
      "업데이트 1의 q′".
   3  One f_θ call (Sec. 3.1): the box under the completion appears, then one bar per position grows
      together — the per-token log-probability estimates, read at once.
   4  The next inner update (Fig. 2 right, Sec. 3.2): same q and o; the prompt mask moves (pm1 → pm2
      and its label, in sequence) and the bars come back with other heights.
   Bar heights and token counts are illustrative. No results. The SVG draws beat 4; render(t) sets
   everything that moves from t alone. */
DeckAnim.define("overview-d1", function (svg, lib) {
  var R = lib.ramp, op = lib.fade;
  var s = [lib.node("s1"), lib.node("s2"), lib.node("s3"), lib.node("s4"),
           lib.node("s5"), lib.node("s6"), lib.node("s7"), lib.node("s8")];
  var labGen = lib.node("lab-gen"), rowB = lib.node("rowB");
  var pm1 = lib.node("pm1"), pm2 = lib.node("pm2"), it1 = lib.node("it1"), it2 = lib.node("it2");
  var fbox = lib.node("fbox"), labLp = lib.node("lab-lp");
  var bars1 = lib.node("bars1"), bars2 = lib.node("bars2");
  var BASE = 548;

  var GEN = 1.5, MASK = 2.6, ONE = 3.6, END = 4.8;       /* beat k plays from beats[k-1] to beats[k] */

  function grow(el, u) {
    op(el, u > 0 ? 1 : 0);
    el.setAttribute("transform", "translate(0," + BASE + ") scale(1," + Math.max(u, 0.001).toFixed(3) +
                    ") translate(0," + (-BASE) + ")");
  }

  function render(t) {
    /* beat 1: the masks leave two cells at a time */
    for (var k = 0; k < 8; k++) { op(s[k], 1 - R(t, 0.1 + 0.14 * k, 0.18)); }
    op(labGen, R(t, 0.05, 0.3));

    /* beat 2: row B drops in, then the prompt mask of update 1 */
    var b = R(t, GEN, 0.55);
    op(rowB, b);
    rowB.setAttribute("transform", "translate(0," + (-40 * (1 - b)).toFixed(2) + ")");
    var first = R(t, GEN + 0.55, 0.35) * (1 - R(t, ONE, 0.25));
    op(pm1, first);
    op(it1, first);

    /* beat 3: one call, all positions at once */
    op(fbox, R(t, MASK + 0.05, 0.3));
    op(labLp, R(t, MASK + 0.35, 0.35));
    var g1 = R(t, MASK + 0.35, 0.5) * (1 - R(t, ONE, 0.3));
    grow(bars1, g1);

    /* beat 4: the next update — mask out, new mask in; old bars down, new bars up */
    var second = R(t, ONE + 0.3, 0.25);
    op(pm2, second);
    op(it2, second);
    grow(bars2, R(t, ONE + 0.5, 0.5));
  }
  return {beats: [0, GEN, MASK, ONE, END], render: render};
});
