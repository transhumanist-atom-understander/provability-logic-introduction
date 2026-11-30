

# Mechanizing metamathematics with modal logic

I think you can divide the proof of Gödel’s incompleteness theorems into the interesting part and the boring part.

The interesting part is the construction of the Gödel sentence in Peano arithmetic.
I mean conceptually interesting, because as tedious as the construction gets, it expresses Gödel’s great insights: that number theory can express its own rules, and that sentences can implicitly refer to themselves.

From there, the incompleteness theorems themselves are a logical exercise.
That’s what I call the boring part.
To me it’s not really boring, because logical exercises are fun.
But there’s nothing new conceptually.

With modal logic, you can make the conceptually boring part completely mechanical.
Modal logic has a decision procedure, and doing it on paper feels like doing long division in elementary school.
But what you’re doing has metamathematical meaning.
Modal logic can take you from the Gödel sentence to the unprovability of the consistency of arithmetic.

I don’t think I can teach you how to do modal logic in a post, but I want to show you what modal logic *can* do.
My post will show you which metamathematical arguments can be formalized in modal logic, and thus mechanized.

## Provability and possibility

We’ll write the provability predicate of $\mathrm{PA}$ as a box: $\Box P$ means $\mathrm{Prov}{\ulcorner A \urcorner}$.

## The Gödel sentence and consistency as sentences of modal logic

The Gödel sentence will appear in modal logic as a sentence equivalent to its own unprovability:

```math
G \leftrightarrow \lnot\Box G
```

The logic has a symbol $\bot$, which we interpret as the $\mathrm{PA}$ sentence $0=1$.
Our modal analogue of consistency is the claim that $\bot$ has no proof: $\lnot\Box\bot$.

## A modal logic analogue of the first incompleteness theorem

So far what we have is just a notation.
Modal logic provides the rules for the behavior of this box.
Or rather, there are different modal logics with different axioms.
Our axioms are all [the Löb conditions for a provability predicate](https://en.wikipedia.org/wiki/Hilbert%E2%80%93Bernays%E2%80%93L%C3%B6b_provability_conditions#The_conditions).
The resulting modal logic is called $\mathrm{K4}$.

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

In $\mathrm{PA}$, this conditional take us from theorems we have for the Gödel sentence to its truth and unprovability (assuming consistency).
We have not just the first but the second premise in $\mathrm{PA}$, because any $\mathrm{PA}$ theorem can be wrapped in a provability predicate like that.
If it’s a theorem, then it has a proof, and we can Gödel code that proof.
This is also one of [the standard conditions for a provability predicate mentioned earlier](https://en.wikipedia.org/wiki/Hilbert%E2%80%93Bernays%E2%80%93L%C3%B6b_provability_conditions#The_conditions).

## The second incompleteness theorem

I don’t think we really needed modal logic to understand that.
But here’s something that I got for the first time as a modal logic argument.
In $\mathrm{K4}$:

```math
\frac{\begin{gathered}\boxdot(G \leftrightarrow \lnot\Box G) \\ \lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
```

Proving this in $\mathrm{K4}$ was my first real experience of the power of modal logic, as a system for tracking quotation levels on paper, instead of in my head.

But this argument is weird, right?
Why does the Gödel sentence have to appear in the premises if it’s not part of the conclusion?

We want just

```math
\frac{\begin{gathered}\lnot\Box\bot\end{gathered}}{\lnot\Box\lnot\Box\bot}
```

And that conditional is in fact a $\mathrm{PA}$ theorem.

So $\mathrm{K4}$ cannot prove all the metamathematical statements we want.
In the next post, I’ll explain how to augment it to get the system $\mathrm{GL}$, synonymous with provability logic.
