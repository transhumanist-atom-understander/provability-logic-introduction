

# Mechanizing metamathematics with modal logic

I think you can divide the proof of Gödel’s incompleteness theorems into the interesting part and the boring part.

The interesting part is the construction of the Gödel sentence in Peano arithmetic.
I mean conceptually interesting, because as tedious as the construction gets, it expresses Gödel’s great insights: that number theory can express its own rules, and that sentences can implicitly refer to themselves.

From there, the incompleteness theorems themselves are a logical exercise.
That’s what I call the boring part, because as fun as it is, there’s nothing new conceptually.

With modal logic, you can make the conceptually boring part completely mechanical.
Modal logic has a decision procedure, and doing it on paper feels like doing long division in elementary school.
But what you’re doing has metamathematical meaning.
Modal logic can take you from the Gödel sentence to the unprovability of the consistency of arithmetic.

I don’t think I can teach you how to do modal logic in a post, but I want to show you what modal logic *can* do.
My post will show you which metamathematical arguments can be formalized in modal logic, and thus mechanized.

## Provability and possibility

We’ll write the provability predicate of $\mathrm{PA}$ as a box: $\Box P$ means $\mathrm{Prov}{\ulcorner A \urcorner}$.
Modal logic provides the rules for the behavior of this box.

Actually, there are different modal logics with different axioms.
To start, we take [the Löb conditions for a provability predicate](https://en.wikipedia.org/wiki/Hilbert%E2%80%93Bernays%E2%80%93L%C3%B6b_provability_conditions#The_conditions) into modal logic.
The resulting modal logic is called $\mathrm{K4}$.

$\mathrm{K4}$ is not the system people call “provability logic”, and we’ll see later what it’s missing.
But it’s enough for formal versions of both of Gödel’s incompleteness theorems, so let’s see that first.

## The Gödel sentence and consistency as sentences of modal logic

The Gödel sentence will appear in modal logic as a sentence equivalent to its own unprovability:

```math
\gamma \leftrightarrow \lnot\Box\gamma
```

$\gamma$ is just an elementary symbol of the logic, a “sentence letter” as some say.
I’ll be putting sentence letters in lowercase, whereas arbitrary sentences are uppercase.

The logic also has a symbol $\bot$ representing falsehood, equivalent to propositional contradictions like $p \land \lnot p$.
Our modal analogue of consistency is the claim that $\bot$ has no proof: $\lnot\Box\bot$.

## A modal logic analogue of the first incompleteness theorem

I’ll write premises above a line and conclusions below it:

```math
\frac{\begin{gathered}P_1\\P_2\end{gathered}}{C}
```

This means $\mathrm{K4}\vdash (P_1 \land P_2) \to C$.

Another abbreviation: $\boxdot A$ means $A \land \Box A$.

A modal logic analogue of the first incompleteness theorem:

```math
\frac{\begin{gathered}\boxdot(\gamma \leftrightarrow \lnot\Box\gamma) \\ \lnot\Box\bot\end{gathered}}{\gamma}
```

This is in fact a theorem of $\mathrm{K4}$.

And also (since the conclusion is equivalent):

```math
\frac{\begin{gathered}\boxdot(\gamma \leftrightarrow \lnot\Box\gamma) \\ \lnot\Box\bot\end{gathered}}{\lnot\Box\gamma}
```

That appears to say that, if $\gamma$ is a sentence asserting its own unprovability, then, assuming consistency, it is both true and unprovable.

## What we want is a $\mathrm{PA}$ theorem

So far all we have are theorems of modal logic onto which we can project metamathematical interpretations.

But the power of our modal logic is its *arithmetic soundness*: that the theorems can be translated to $\mathrm{PA}$ theorems.

But before getting into how that works, let’s start with what $\mathrm{PA}$ theorems we might like to have.

We already have, for the sentence $G$ constructed according to Gödel’s recipe:

```math
\mathrm{PA}\vdash G \leftrightarrow \lnot\mathrm{Prov}(\ulcorner G \urcorner)
```

One thing we want to say is that $\mathrm{PA}$, augmented with the assumption of its own consistency, does in fact prove $G$:

```math
\mathrm{PA}\vdash \lnot\mathrm{Prov}(\ulcorner 0=1 \urcorner) \to G
```

## From $\mathrm{K4}$ to $\mathrm{PA}$

We’re going to interpret our sentences of modal logic.
That has a technical meaning: we’ll replace each sentence letter with a sentence of $\mathrm{PA}$, translate boxes to provability predicates, and translate all instances of $\bot$ to $0=1$.
The arithmetic soundness of $\mathrm{K4}$ means that when you interpret a $\mathrm{K4}$ theorem, the result is a $\mathrm{PA}$ theorem, regardless of which $\mathrm{PA}$ sentences you replaced the sentence letters with.

Interpreting our $\mathrm{K4}$ formalization of Gödel’s first incompleteness theorem, replacing the sentence letter $\gamma$ with the complicated $\mathrm{PA}$ sentence $G$:

```math
\mathrm{PA}\vdash ((G \leftrightarrow \lnot\mathrm{Prov}(\ulcorner G \urcorner)) \land \mathrm{Prov}(\ulcorner G \leftrightarrow \lnot\mathrm{Prov}(\ulcorner G \urcorner) \urcorner) \land \lnot\mathrm{Prov}(\ulcorner 0=1 \urcorner)) \to G
```

On the left side of that implication, we see one thing that we have in $\mathrm{PA}$, that $G \leftrightarrow \lnot\mathrm{Prov}(\ulcorner G \urcorner)$.

In fact, we also have the next term:

```math
\mathrm{PA}\vdash \mathrm{Prov}\bigl(\ulcorner G \leftrightarrow \lnot\mathrm{Prov}(\ulcorner G \urcorner) \urcorner\bigr)
```

Any $\mathrm{PA}$ theorem can be wrapped in a provability predicate like this.
If it’s a theorem, then it has a proof, and we can Gödel code that proof.
This is also one of [the standard conditions for a provability predicate mentioned earlier](https://en.wikipedia.org/wiki/Hilbert%E2%80%93Bernays%E2%80%93L%C3%B6b_provability_conditions#The_conditions).

Since we have this implication by arithmetic soundness of $\mathrm{K4}$, and we have those first two terms of the antecedent, then we have what we wanted in $\mathrm{PA}$, to repeat:

```math
\mathrm{PA}\vdash \lnot\mathrm{Prov}(\ulcorner 0=1 \urcorner) \to G
```

## The second incompleteness theorem

I don’t think we really needed modal logic to understand that.
But here’s something that I got for the first time as a modal logic argument.
In $\mathrm{K4}$:

```math
\frac{\begin{gathered}\boxdot(\gamma \leftrightarrow \lnot\Box\gamma) \\ \lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
```

Proving this in $\mathrm{K4}$ was my first real experience of the power of modal logic, as a system for tracking quotation levels on paper, instead of in my head.

But this argument is weird, right?
Why does the Gödel sentence have to appear in the premises if it’s not part of the conclusion?

We want just

```math
\frac{\begin{gathered}\lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
```

And in fact, in $\mathrm{PA}$ we have:

```math
\mathrm{PA}\vdash \lnot\mathrm{Prov}(\ulcorner 0=1 \urcorner) \to \lnot\mathrm{Prov}\bigl(\ulcorner \lnot\mathrm{Prov}(\ulcorner 0=1 \urcorner) \urcorner\bigr)
```

So $\mathrm{K4}$ cannot prove all the metamathematical statements we want.
In the next post, I’ll explain how to augment it to get the system $\mathrm{GL}$, synonymous with provability logic.
