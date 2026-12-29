/* overview-mf — instantaneous vs average velocity on one trajectory (Fig. 3 left, redrawn).

   Storyboard
   0  Flow Matching: the curved path from noise to data, followed by eight small steps; v is evaluated
      at each of them. (Sec. 3, Eq. 2 and the Euler method)
   1  One big step: the small steps leave, the tangent at eps is extended over the whole interval and
      lands off the path. (Sec. 3, "coarse discretizations over curved trajectories")
   2  Average velocity: r leaves t = 1 and slides to 0 along the path; the chord from eps to z_r is
      (t-r)u. It starts along the tangent (lim r->t u = v) and ends on the data point. (Eq. 3, 12)
   3  The gap between the two end points is drawn: Eq. 6 times (t-r) says it is (t-r)^2 du/dt. The next
      slides derive it.
   No results. The SVG draws beat 3; render(t) sets everything that moves from t alone. */
DeckAnim.define("overview-mf", function (svg, lib) {
  var R = lib.ramp, op = lib.fade;
  var el = {};
  ["small", "lab-small", "euler", "xhat", "lab-v", "lab-xhat", "chord", "zr", "lab-u", "lab-zr",
   "gap", "lab-gap", "x0"].forEach(function (k) { el[k] = lib.node(k); });
  /* geometry: the same Bezier as make_overview_mf.py */
  var P = [[150, 340], [570, 250], [1100, 150], [1440, 352]];
  function B(s) {
    var a = (1 - s) * (1 - s) * (1 - s), b = 3 * s * (1 - s) * (1 - s), c = 3 * s * s * (1 - s), d = s * s * s;
    return [a * P[0][0] + b * P[1][0] + c * P[2][0] + d * P[3][0],
            a * P[0][1] + b * P[1][1] + c * P[2][1] + d * P[3][1]];
  }
  var XH = [P[0][0] + 3 * (P[1][0] - P[0][0]), P[0][1] + 3 * (P[1][1] - P[0][1])];
  var GAP = [[XH[0], XH[1] + 16], [P[3][0], P[3][1] - 18]];
  /* an arrow stops at the rim of the dot it points at */
  function short(b, d) {
    var dx = b[0] - P[0][0], dy = b[1] - P[0][1], L = Math.sqrt(dx * dx + dy * dy);
    var k = L > d ? (L - d) / L : 0;
    return [P[0][0] + dx * k, P[0][1] + dy * k];
  }
  var XE = short(XH, 14);
  var EULER = 1.2, MEAN = 3.0, END = 3.9;                 /* beat k plays beats[k-1] -> beats[k] */

  function render(t) {
    /* beat 1 */
    var gone = R(t, 0, 0.35);
    op(el.small, 1 - gone); op(el["lab-small"], 1 - gone);
    var e = R(t, 0.3, 0.7);
    el.euler.setAttribute("d", "M" + P[0][0] + " " + P[0][1] + "L" +
      lib.lerp(P[0][0], XE[0], e).toFixed(1) + " " + lib.lerp(P[0][1], XE[1], e).toFixed(1));
    op(el.euler, e > 0 ? 1 : 0);
    op(el["lab-v"], R(t, 0.6, 0.3));
    op(el.xhat, R(t, 0.95, 0.2)); op(el["lab-xhat"], R(t, 0.95, 0.25));
    /* beat 2: r slides from 1 to 0 */
    var s = R(t, EULER + 0.05, 1.45), z = B(s), c = short(z, 16);
    el.chord.setAttribute("d", "M" + P[0][0] + " " + P[0][1] + "L" + c[0].toFixed(1) + " " + c[1].toFixed(1));
    op(el.chord, s > 0.04 ? 1 : 0);
    el.zr.setAttribute("cx", z[0].toFixed(1)); el.zr.setAttribute("cy", z[1].toFixed(1));
    op(el.zr, R(t, EULER + 0.05, 0.15) * (1 - R(t, EULER + 1.45, 0.2)));
    el["lab-zr"].setAttribute("x", (z[0] - 30).toFixed(1)); el["lab-zr"].setAttribute("y", (z[1] + 16).toFixed(1));
    op(el["lab-zr"], R(t, EULER + 0.35, 0.2) * (1 - R(t, EULER + 1.1, 0.2)));
    op(el["lab-u"], R(t, EULER + 1.4, 0.3));
    /* beat 3 */
    var g = R(t, MEAN + 0.05, 0.5);
    el.gap.setAttribute("d", "M" + GAP[0][0] + " " + GAP[0][1] + "L" +
      lib.lerp(GAP[0][0], GAP[1][0], g).toFixed(1) + " " + lib.lerp(GAP[0][1], GAP[1][1], g).toFixed(1));
    op(el.gap, g > 0.08 ? 1 : 0);
    op(el["lab-gap"], R(t, MEAN + 0.5, 0.3));
  }
  return {beats: [0, EULER, MEAN, END], render: render};
});
