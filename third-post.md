

Incompleteness.
We want a sentence that is neither provable nor refutable in Peano Arithmetic ($\mathrm{PA}$).

Gödel's sentence, right?
$G$, which says "there's no proof of $G$".

$\mathrm{PA}$ can prove that, assuming consistency, there is no proof of $G$.

$$
\mathrm{PA}\vdash \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \imp \lnot \mathrm{Prov}(\ulcorner G \urcorner)
$$

Which, yes, is precisely what $G$ says.
Assuming consistency, it's an unprovable truth.

But that's not what we're looking for.
Is $G$ refutable?
That is, is there a proof of $\lnot G$?

Even assuming consistency, $\mathrm{PA}$ cannot rule out a refutation of $G$:

$$
\mathrm{PA}\nvdash \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \imp \lnot \mathrm{Prov}(\ulcorner \lnot G \urcorner)
$$

There is a sentence that is neither provable nor refutable, according to $\mathrm{PA}$ with consistency of $\mathrm{PA}$.

$G$ asserts the nonexistence of a proof of $G$.
Can be thought of as describing this program:

    for proof in PA:
        if proof proves G:
            return False

$G$ is the assertion that this program runs forever, without finding a proof of $G$.

    for proof in PA:
        if proof proves R:
            return False
        if proof proves ¬R:
            return True

$R$ is the assertion that this program returns True.
In fact you can think of this program as computing the truth value of $R$.

$R$ is the Rosser sentence.

Like the Gödel sentence, $R$ cannot be proved in $\mathrm{PA}$.
And like the Gödel sentence, this can be proved in $\mathrm{PA}$ with consistency:

$$
\mathrm{PA}\vdash \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \imp \lnot \mathrm{Prov}(\ulcorner R \urcorner)
$$

But also, $R$ cannot be refuted in $\mathrm{PA}$, and this can be proved in $\mathrm{PA}$ with consistency:

$$
\mathrm{PA}\vdash \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \imp \lnot \mathrm{Prov}(\ulcorner \lnot R \urcorner)
$$

Previously [I posted about provability logic](https://www.lesswrong.com/posts/4Ydvw5dEomWZ9cphq/modal-logic-as-a-decision-procedure-for-the-pa-provability), and I said that there was a omplete answer to any question about the $\mathrm{PA}$ provability predicate.
You translate it into the modal logic $\mathrm{GL}$, and use the decision procedure.

But we wanted to demonstrate a sentence that is, assuming consistency of $\mathrm{PA}$, neither provable nor refutable in $\mathrm{PA}$.
And that took us beyond the logic of the provability predicate, and required discussing proof orderings.
$\mathrm{GL}$ is the complete answer to any question within its language, but proving incompleteness in this sense took us beyond the language of $\mathrm{GL}$.

$\mathrm{GL}$ can be extended with an ordering operator to express sentences like the Rosser sentence.
The resulting logic is also decidable.
I have relied on this decision procedure for open source game theory, to resolve matches between agents that base their decisions on simultaneous searches like the one in the Rosser sentence.
For example, in [my post on a simultaneous search FairBot](https://www.lesswrong.com/posts/4Ehdscv6z9avpkmQy/cooperation-with-simultaneous-proof-search).
