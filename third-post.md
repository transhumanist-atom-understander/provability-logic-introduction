

Incompleteness.
We want a sentence that is neither provable nor refutable in Peano Arithmetic ($\mathrm{PA}$).

Gödel's sentence, right?
$G$, which says "there's no proof of $G$".

$\mathrm{PA}$ can prove that, assuming consistency, there is no proof of $G$:

$$
\mathrm{PA}\vdash \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \imp \lnot \mathrm{Prov}(\ulcorner G \urcorner)
$$

Which, yes, is precisely what $G$ says.
Assuming consistency, it's an unprovable truth.

But that's not what we're looking for.
Is $G$ refutable?
That is, is there a proof of $\lnot G$?

Even assuming consistency, $\mathrm{PA}$ cannot rule out a refutation of $G$.
