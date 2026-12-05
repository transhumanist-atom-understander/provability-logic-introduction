

# Gödel's second incompleteness theorem in English

Consider a formal system that can do Peano arithmetic.
We'll call it $\mathrm{PA}$.

$\mathrm{PA}$ has a predicate representing provability in $\mathrm{PA}$.

It also has a statement representing its own consistency.
Using the provability predicate, you can write the claim "there's no proof of 0=1".

Gödel's second incompleteness theorem says that if $\mathrm{PA}$ is in fact consistent, then it cannot prove itself consistent.
This sentence in $\mathrm{PA}$ asserting the consistency of $\mathrm{PA}$ is not provable.

# Gödel's second incompleteness theorem in PA

Let $\mathrm{Prov}(x)$ be the provability predicate, so that $\mathrm{Prov}(\ulcorner P \urcorner)$ says $P$ is provable.

The second incompleteness theorem, expressed as a $\mathrm{PA}$ theorem:

$$
\rul{\lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner)}{\lnot \mathrm{Prov}(\ulcorner \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \urcorner
$$

$\mathrm{PA}$ does prove this.
(That is, it proves a material conditional, with the premise above the line as the antecedent, and the conclusion below the line as the consequent.)

# Gödel's second incompleteness theorem in modal logic

[I previously posted](https://www.lesswrong.com/posts/TGJZ3qkGnke3kTyBq/mechanizing-metamathematics-with-modal-logic) about translating $\mathrm{PA}$ sentences about provability.

We start by translating notation: $\Box P$ is $\mathrm{Prov}(\ulcorner P \urcorner)$, $\bot$ is $0=1$.

The second incompleteness theorem, then, is

$$
\frac{\begin{gathered}\lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
$$

In my previous post I wrote about $\mathrm{K4}$, a system of modal logic that includes the basic axioms we expect to hold of a provability predicate.
The second incompleteness theorem, in the form above, was *not* a theorem of $\mathrm{K4}$.
$\mathrm{K4}$ could prove a version with the Gödel sentence $G$ from the first incompleteness theorem in the premises:

$$
\frac{\begin{gathered}G \leftrightarrow \lnot\Box G \\ \Box( G \leftrightarrow \lnot\Box G) \\ \lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
$$

But the version without $G$ is not a $\mathrm{K4}$ theorem.

New axiom schema:

$$
\frac{\begin{gathered}\Box(\Box P \to P)\end{gathered}}{\Box P}
$$

Solovay: $\mathrm{GL}\vdash A$ if and only if $\mathrm{PA}\vdash A^*$ for every way $*$ of reading
the sentence letters of $A$ as sentences of arithmetic, $\Box$ as $\mathrm{Prov}$, and $\bot$ as $0=1$.

$\mathrm{GL}$ is decidable, so any question about $\mathrm{PA}$ provability that can be written in
modal logic can be decided.
