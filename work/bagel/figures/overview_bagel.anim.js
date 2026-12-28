/* overview_bagel — from the External Diffuser to BAGEL's one sequence, five stops.
   Storyboard (one event per beat; the slide opens still on beat 0):
   0  External Diffuser (Sec. 2.1): LLM/VLM -> a few condition tokens -> a separate diffusion model.
   1  One sequence (Sec. 2.1-2.2): the two-module pipeline leaves; text, image 1 (noised VAE, clean
      VAE, ViT), text and image 2 (noised VAE) appear as one row of tokens.
   2  MoT hard routing (Sec. 2.4, Fig. 2): the two expert columns appear with their routing lines —
      text and ViT to the Und. expert, VAE to the Gen. expert.
   3  Shared attention (Fig. 2): one self-attention bar joins both experts' QKV and feeds both FFNs.
   4  What a later token sees (Sec. 2.3, Fig. 15a): later tokens attend to image 1's clean VAE and
      ViT (ring, arrow); image 1's noised VAE steps back and is crossed out.
   The SVG draws beat 4; render(t) sets everything from t. Token counts are illustrative. */
DeckAnim.define("overview-bagel", function (svg, lib) {
  var R = lib.ramp, op = lib.fade;
  var diff = lib.node("diffuser"), seq = lib.node("seq"), experts = lib.node("experts");
  var attn = lib.node("attn"), see = lib.node("see"), oldNoised = lib.node("old-noised");
  var titles = lib.node("titles");

  var ONE = 1.2, ROUTE = 2.4, ATT = 3.5, SEE = 4.7;     /* beat k plays from beats[k-1] to beats[k] */

  function render(t) {
    /* beat 1: the pipeline leaves (first half), the row comes in (second half) */
    op(diff, 1 - R(t, 0, 0.5));
    var s = R(t, 0.5, 0.7);
    op(seq, s);
    seq.setAttribute("transform", "translate(0," + (16 * (1 - s)).toFixed(2) + ")");
    /* beat 2: experts and routing */
    op(experts, R(t, ONE + 0.1, 0.9));
    /* beat 3: shared attention */
    var a = R(t, ROUTE + 0.1, 0.9);
    op(attn, a);
    /* the expert titles wait just over the QKV on beat 2, then rise above the FFN */
    titles.setAttribute("transform", "translate(0," + (150 * (1 - a)).toFixed(2) + ")");
    /* beat 4: what a later token sees; image 1's noised VAE steps back */
    var v = R(t, ATT + 0.1, 0.9);
    op(see, v);
    oldNoised.setAttribute("opacity", (1 - 0.6 * v).toFixed(3));
  }
  return {beats: [0, ONE, ROUTE, ATT, SEE], render: render};
});
