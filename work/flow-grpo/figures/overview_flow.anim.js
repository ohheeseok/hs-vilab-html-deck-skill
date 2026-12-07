/* overview_flow — ODE vs SDE sampling and what GRPO reads from it, four stops.
   Storyboard (one event per beat; the slide opens still on beat 0):
   0  ODE (Sec. 4, Eq. 6): one grey path from a start point to t = 0; a dashed re-run lies on top of it —
      the same start gives the same path. The baseline the presenter talks over.
   1  SDE (Eq. 7–9): from the same start four sky-blue paths draw themselves together and part step by
      step; the ODE path steps back (0.35). One event: the paths appear at once.
   2  One step enlarged (Eq. 9): at step 4 of the second path a Gaussian appears — the next state's
      distribution — with the sampled point marked: its density gives the ratio.
   3  The group (Eq. 4, Fig. 2, App. C.3): a panel of G = 4 rollouts of "A photo of four cups", each from
      its own initial noise, with the counting reward and the normalised advantage; rows appear together.
   Path shapes and cup counts are illustrative. The SVG draws beat 3; render(t) sets all from t. */
DeckAnim.define("overview-flow", function (svg, lib) {
  var R = lib.ramp, op = lib.fade;
  var ode = lib.node("ode"), ode2 = lib.node("ode2"), labOde = lib.node("lab-ode");
  var sde = [lib.node("sde1"), lib.node("sde2"), lib.node("sde3"), lib.node("sde4")];
  var labRerun = lib.node("lab-rerun"), labSde = lib.node("lab-sde"), gauss = lib.node("gauss"), grp = lib.node("grp");
  var L = sde.map(function (p) { return p.getTotalLength(); });
  var L0 = ode2.getTotalLength();

  var SDE = 1.4, ONE = 2.5, GRP = 3.6;          /* beat k plays from beats[k-1] to beats[k] */

  function render(t) {
    /* beat 0 is still: the ODE path and its re-run on top */
    op(ode, 1 - 0.65 * R(t, 0, 0.4));
    op(ode2, 1 - R(t, 0, 0.3));
    op(labRerun, 1 - R(t, 0, 0.3));
    op(labOde, 1);

    /* beat 1: four SDE paths draw from the shared start */
    var d = R(t, 0.2, 1.0);
    for (var i = 0; i < 4; i++) {
      lib.set(sde[i], {"stroke-dasharray": L[i].toFixed(1) + " " + L[i].toFixed(1),
                       "stroke-dashoffset": (L[i] * (1 - d)).toFixed(1)});
      op(sde[i], d > 0 ? 1 : 0);
    }
    op(labSde, R(t, 1.0, 0.3));

    /* beat 2: the Gaussian at one step */
    op(gauss, R(t, SDE + 0.1, 0.5));
    /* beat 3: the group panel */
    var g = R(t, ONE + 0.1, 0.6);
    op(grp, g);
    grp.setAttribute("transform", "translate(" + (30 * (1 - g)).toFixed(2) + ",0)");
  }
  return {beats: [0, SDE, ONE, GRP], render: render};
});
