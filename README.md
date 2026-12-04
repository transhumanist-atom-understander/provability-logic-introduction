

# Mechanizing metamathematics with modal logic

I think you can divide the proof of Gödel’s incompleteness theorems into the interesting part and the boring part.

The interesting part is the construction of the Gödel sentence in Peano arithmetic.
I mean conceptually interesting, because as tedious as the construction gets, it expresses Gödel’s great insights: that number theory can express its own rules, and that sentences can implicitly refer to themselves.

From there, the incompleteness theorems themselves are a logical exercise.
I think logical exercises are fun, but I call this the boring part anyway because there’s nothing new conceptually.

With modal logic, you can make the conceptually boring part completely mechanical.
There’s a decision procedure for whether a sentence is a theorem, and doing it on paper feels as mindless as long division.
Don’t imagine step-by-step proof, which has an element of creativity.
It’s closer in spirit to making a truth table, both because it’s algorithmic, and because it’s based on the semantics of the logic.

I don’t think I can teach you how to do modal logic in a post, but I want to show you what modal logic *can* do.
I’ll show you which metamathematical arguments can be formalized in modal logic, and thus mechanized.

## The Gödel sentence and consistency as sentences of modal logic

Before we can turn the crank on the decision procedure, we need to see what metamathematical statements look like in modal logic.

We’ll write the provability predicate of $\mathrm{PA}$ as a box: $\Box P$ means $\mathrm{Prov}(\ulcorner P \urcorner)$.

The Gödel sentence will appear in modal logic as a sentence equivalent to its own unprovability:

```math
G \leftrightarrow \lnot\Box G
```

The logic has a symbol $\bot$, which we interpret as the $\mathrm{PA}$ sentence $0=1$.
Our modal analogue of consistency is the claim that $\bot$ has no proof: $\lnot\Box\bot$.

## The modal logic axioms for a provability predicate

So far what we have is just a notation.
Modal logic provides the rules for the behavior of this box.

Or rather, there are different modal logics with different axioms.
Our axioms are all [the Löb conditions for a provability predicate](https://en.wikipedia.org/wiki/Hilbert%E2%80%93Bernays%E2%80%93L%C3%B6b_provability_conditions#The_conditions).
The resulting modal logic is called $\mathrm{K4}$.

$\mathrm{K4}$ is not the system people usually mean by “provability logic”, and by the end of the post you’ll see why we want to add more axioms.
But it’s enough for the incompleteness theorems, so let’s stick with it.

## A modal logic analogue of the first incompleteness theorem

Next let’s start seeing what metamathematical arguments can be formalized in $\mathrm{K4}$.

I’ll write premises above a line and conclusions below it:

```math
\frac{\begin{gathered}P_1\\P_2\end{gathered}}{C}
```

This means $\mathrm{K4}\vdash (P_1 \land P_2) \to C$.

A modal logic analogue of the first incompleteness theorem:

```math
\frac{\begin{gathered}G \leftrightarrow \lnot\Box G \\ \Box(G \leftrightarrow \lnot\Box G) \\ \lnot\Box\bot\end{gathered}}{G}
```

And also (since the conclusion is equivalent):

```math
\frac{\begin{gathered}G \leftrightarrow \lnot\Box G \\ \Box(G \leftrightarrow \lnot\Box G) \\ \lnot\Box\bot\end{gathered}}{\lnot\Box G}
```

If $G$ is a sentence asserting its own unprovability, then, assuming consistency, it is both true and unprovable.

We have two ways of reading these.
One is as a conditional in $\mathrm{K4}$, in which we view $G$ as an elementary symbol.
But the other is as a conditional in $\mathrm{PA}$, concerning a sentence $G$, with some complicated internal structure.

In $\mathrm{PA}$, we have as theorems not just the first but the second premise, because any $\mathrm{PA}$ theorem can be wrapped in a provability predicate like that.
If it’s a theorem, then it has a proof, and we can Gödel code that proof.
This is also one of [the standard conditions for a provability predicate mentioned earlier](https://en.wikipedia.org/wiki/Hilbert%E2%80%93Bernays%E2%80%93L%C3%B6b_provability_conditions#The_conditions).

From one perspective, we have just written out an argument we can make in $\mathrm{PA}$ in modal logic notation.
But another perspective is that you have prepared input for the $\mathrm{K4}$ decision procedure.
You can think of that as a computer program, although this example is easy by hand.

## The second incompleteness theorem

We certainly don’t need modal logic to understand why the Gödel sentence is (assuming consistency) true and unprovable.
But here’s something that I got for the first time as a modal logic argument.
In $\mathrm{K4}$:

```math
\frac{\begin{gathered}G \leftrightarrow \lnot\Box G \\ \Box(G \leftrightarrow \lnot\Box G) \\ \lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
```

Proving this in $\mathrm{K4}$ was my first real experience of the power of modal logic, as a system for tracking quotation levels on paper, instead of in my head.

## What’s missing from $\mathrm{K4}$

But this argument is weird, right?
Why does the Gödel sentence have to appear in the premises if it’s not part of the conclusion?

We want just

```math
\frac{\begin{gathered}\lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
```

And that conditional is in fact a $\mathrm{PA}$ theorem.

So $\mathrm{K4}$ cannot prove all the metamathematical statements we want.
In the next post, I’ll explain how to augment it to get the system $\mathrm{GL}$.
We’ll see that $\mathrm{GL}$ is in a sense the final answer for the logic of the provability predicate, but we’ll also see what metamathematical arguments are still beyond it.
