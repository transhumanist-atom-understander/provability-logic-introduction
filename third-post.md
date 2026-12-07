

We want a sentence that is neither provable nor refutable in Peano arithmetic ($\mathrm{PA}$).
(By a "refutation" I mean a proof of the negation.)

Gödel's sentence, right?
$G$, which says "there's no proof of $G$".

$\mathrm{PA}$ can prove that, assuming consistency, there is no proof of $G$.

$$
\mathrm{PA}\vdash \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \to \lnot \mathrm{Prov}(\ulcorner G \urcorner)
$$

Which, yes, is precisely what $G$ says.
Assuming consistency, it's an unprovable truth.

Very deep and interesting, but that's not what we're looking for.

Is $G$ refutable?
That is, is there a proof of $\lnot G$?

Even assuming consistency, $\mathrm{PA}$ cannot rule out a refutation of $G$:

$$
\mathrm{PA}\nvdash \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \to \lnot \mathrm{Prov}(\ulcorner \lnot G \urcorner)
$$

This clashes with what I thought I knew, at the level of knowledge where you've read *Gödel, Escher, Bach* and forgotten most of it.

A formal system that can express Peano arithmetic cannot be both consistent and complete.
Gödel proved this, using his self-referential sentence, right?

Not quite.
Consistency does not rule out a refutation of $G$, and thus does not rule out completeness.
Or rather, $G$ is not the sentence to use to prove that consistency rules out completeness.

Not long after Gödel's paper, a guy named Rosser filled in the gap.
The Rosser sentence is neither provable nor refutable, according to $\mathrm{PA}$ with consistency of $\mathrm{PA}$.

Expressing it will require going beyond the provability predicate used to write $G$.
Previously [I posted about provability logic](https://www.lesswrong.com/posts/4Ydvw5dEomWZ9cphq/modal-logic-as-a-decision-procedure-for-the-pa-provability), and I said that there was a complete answer to any question about the $\mathrm{PA}$ provability predicate.
You translate it into modal logic, and use the decision procedure.
But that only works for questions within its language, and for the Rosser sentence we'll have to go beyond it.

## The Gödel and Rosser sentences as claims about proof searches

$G$ asserts the nonexistence of a proof of $G$.
It can be thought of as describing this program:

    for proof in PA:
        if proof proves G:
            return False

$G$ is the assertion that this program runs forever, without finding a proof of $G$.

I'll call the Rosser sentence $R$.
It's defined in terms of a simultaneous search through $\mathrm{PA}$ proofs for either a proof or refutation of $R$:

    for proof in PA:
        if proof proves R:
            return False
        if proof proves ¬R:
            return True

$R$ is the assertion that this program returns True.

## Incompleteness: the Rosser sentence is neither provable nor refutable

Like the Gödel sentence, $R$ cannot be proved in $\mathrm{PA}$.
And like the Gödel sentence, this can be proved in $\mathrm{PA}$ with consistency:

$$
\mathrm{PA}\vdash \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \to \lnot \mathrm{Prov}(\ulcorner R \urcorner)
$$

But also, $R$ cannot be refuted in $\mathrm{PA}$, and this can be proved in $\mathrm{PA}$ with consistency:

$$
\mathrm{PA}\vdash \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \to \lnot \mathrm{Prov}(\ulcorner \lnot R \urcorner)
$$

You can prove these both by way of an intermediate lemma, which I like because it looks sort of like a variant of the Gödel sentence.
For the Gödel sentence we have that it is true iff it is not provable:

$$
\mathrm{PA}\vdash G \leftrightarrow \lnot \mathrm{Prov}(\ulcorner G \urcorner)
$$

For the Rosser sentence, we have that it is provable iff it is refutable:

$$
\mathrm{PA}\vdash \mathrm{Prov}(\ulcorner R \urcorner) \leftrightarrow \mathrm{Prov}(\ulcorner \lnot R \urcorner)
$$

## The logic of simultaneous search

Modal logic can be extended with an ordering operator to express sentences like the Rosser sentence, and the resulting logic is also decidable.
I'm interested in the kind of simultaneous search we see in the Rosser sentence definition as a tool for game theory, and I relied on this logic for [my post on a simultaneous search FairBot](https://www.lesswrong.com/posts/4Ehdscv6z9avpkmQy/cooperation-with-simultaneous-proof-search).
