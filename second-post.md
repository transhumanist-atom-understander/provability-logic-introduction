

## Gödel's second incompleteness theorem in English

Consider a formal system that can do Peano arithmetic.
We'll call it $\mathrm{PA}$.

$\mathrm{PA}$ has a predicate representing provability in $\mathrm{PA}$.

It also has a statement representing its own consistency.
Using the provability predicate, you can write the claim "there's no proof of 0=1".

Gödel's second incompleteness theorem says that if $\mathrm{PA}$ is in fact consistent, then it cannot prove itself consistent.
This sentence in $\mathrm{PA}$ asserting the consistency of $\mathrm{PA}$ is not provable.

## Gödel's second incompleteness theorem in $\mathrm{PA}$

Let $\mathrm{Prov}(x)$ be the provability predicate, so that $\mathrm{Prov}(\ulcorner P \urcorner)$ says $P$ is provable.

The second incompleteness theorem, expressed as a $\mathrm{PA}$ theorem:

$$
\frac{\begin{gathered}\lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner)\end{gathered}}{\lnot \mathrm{Prov}(\ulcorner \lnot \mathrm{Prov}(\ulcorner 0=1 \urcorner) \urcorner)}
$$

$\mathrm{PA}$ does prove this.
(That is, it proves a material conditional, with the premise above the line as the antecedent, and the conclusion below the line as the consequent.)

## Gödel's second incompleteness theorem in modal logic

[I previously posted](https://www.lesswrong.com/posts/TGJZ3qkGnke3kTyBq/mechanizing-metamathematics-with-modal-logic) about translating $\mathrm{PA}$ sentences about provability.

We start by translating notation: $\Box P$ is $\mathrm{Prov}(\ulcorner P \urcorner)$, $\bot$ is $0=1$.

The second incompleteness theorem, then, is

$$
\frac{\begin{gathered}\lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
$$

In my previous post I wrote about $\mathrm{K4}$, a system of modal logic that includes the basic axioms we expect to hold of a provability predicate.

The second incompleteness theorem, in the form above, was *not* a theorem of $\mathrm{K4}$.

What we could prove in $\mathrm{K4}$ was a conditional that includes the Gödel sentence in the premises:

$$
\frac{\begin{gathered}G \leftrightarrow \lnot\Box G \\ \Box( G \leftrightarrow \lnot\Box G) \\ \lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
$$

That makes sense, because you do use the Gödel sentence to prove the incompleteness theorem.

But the way I sold $\mathrm{K4}$ was that it mechanizes metamathematics.
What's cool about it is it has a decision procedure based on the semantics.

But $\mathrm{K4}$ doesn't give us a decision procedure for statements about provability in $\mathrm{PA}$.
We can tell because Gödel's second theorem is a $\mathrm{PA}$ theorem, but its translation into modal logic is not a $\mathrm{K4}$ theorem.
So just translating from $\mathrm{PA}$ to modal logic and running the $\mathrm{K4}$ decision procedure doesn't work.

## Deciding $\mathrm{PA}$ statements about provability

We *can* decide statements about provability in $\mathrm{PA}$ with modal logic.
We do it by adding Löb's theorem as an axiom schema.
For every sentence $P$, this is an axiom:

$$
\frac{\begin{gathered}\Box(\Box P \to P)\end{gathered}}{\Box P}
$$

Adding those axioms to $\mathrm{K4}$, the resulting modal logic is called $\mathrm{GL}$, for Gödel and Löb.

$\mathrm{GL}$, like $\mathrm{K4}$, is decidable.
Unlike $\mathrm{K4}$, $\mathrm{GL}$ proves every statement about provability that $\mathrm{PA}$ proves.

We'll have to get more precise about that.
(Is "the twin prime conjecture is provable" a statement about provability?)

## Interpreting $\mathrm{GL}$ as $\mathrm{PA}$

We'll start by getting more precise about interpreting $\mathrm{GL}$ sentences as $\mathrm{PA}$ sentences.
I think of interpreting as a little find-and-replace script: replace $\bot$ with $0=1$, replace each $\Box A$ with $\mathrm{Prov}(\ulcorner A \urcorner)$.
But we also have to replace "sentence letters", elementary symbols of the modal logic, with $\mathrm{PA}$ sentences.
For example, the letter $G$ with the complex Gödel statement we constructed in $\mathrm{PA}$.

The usual way to think about an interpretation is not as a program but as a function: an interpretation of a modal logic sentence is a mapping from all the sentence letters to sentences of $\mathrm{PA}$.

A sentence is a theorem of $\mathrm{GL}$ if and only if, under every interpretation, the resulting $\mathrm{PA}$ sentence is a theorem of $\mathrm{PA}$.

It's no surprise that a $\mathrm{GL}$ theorem, when interpreted, is a $\mathrm{PA}$ theorem.
I've been assuming this property, "arithmetic soundness", without stating it.

The profound theorem is "arithmetic completeness": that any modal logic sentence that is a $\mathrm{PA}$ theorem under every interpretation is a $\mathrm{GL}$ theorem.
For example, Gödel's second incompleteness theorem is a simple case, with no sentence letters to interpret.
When translated to $\mathrm{PA}$, it's a $\mathrm{PA}$ theorem, so it's a $\mathrm{GL}$ theorem.

$\mathrm{GL}$ is decidable, so any question about $\mathrm{PA}$ provability that can be written in
modal logic can be decided.

## Modal logic: proving Löb's theorem, or assuming it?

We took Löb's theorem as an axiom of $\mathrm{GL}$.

If you see anyone on LessWrong doing a modal logic proof of Löb's theorem, they're not using $\mathrm{GL}$, they're using $\mathrm{K4}$.
Like with the statement of Gödel's second theorem, the argument requires an extra self-referential sentence.

The arithmetic completeness of $\mathrm{GL}$ shows, in a way, that this is the *last* metamathematical proof you need to do in $\mathrm{K4}$.
Once you've proved Löb's theorem, you can take it as an axiom in $\mathrm{GL}$ and decide everything else you can state within the language.

But what do we actually want to prove, beyond Löb's theorem?
When I read expositions of provability logic, once they've explained $\mathrm{GL}$, they don't seem to have interesting example sentences to run through the decision procedure.

The $\mathrm{GL}$ decision procedure helps with applications of provability logic to other subjects.
For me that's open-source game theory.
To do [an open-source prisoner's dilemma tournament](https://arxiv.org/abs/1401.5577), you use $\mathrm{GL}$ to resolve the matches.

But if you want a nice mechanical approach to Gödel's incompleteness theorems and Löb's theorem, you want $\mathrm{K4}$.
