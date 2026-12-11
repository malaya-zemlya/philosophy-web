---
id: concept-bayesian-inference
type: concept
title: Bayesian inference (Bayesian epistemology)
headword: Bayesian inference
author: generic
status: asserted
tags: [epistemology, probability, bayesian, learning]
uses_concept: [concept-epistemology]
style: encyclopedia
created: 2026-12-10
---

*Bayesian inference* is a theory of how evidence should change belief. It treats belief as a matter of
degree, measured by probabilities between 0 and 1, and holds that a rational agent who learns something
new should revise those probabilities by a single rule, *conditionalization*, derived from Bayes's
theorem. In philosophy the view is called *Bayesian epistemology*; in statistics and machine learning
the same rule is the basis of Bayesian methods of estimating and learning from data
(Lin, [2022](../sources/sep-epistemology-bayesian.md)).

### Degrees of belief

Ordinary talk treats belief as all-or-nothing, but we are more confident of some things than others.
The Bayesian represents an agent's state of mind by a *credence function* that assigns each proposition
a number: 1 for certainty, 0 for certain falsehood, 0.5 for even odds. The first core norm,
*probabilism*, requires these credences to obey the laws of probability. Frank Ramsey
([1926/1931](../sources/ramsey-1931.md)) gave the classic argument for it. Credences can be measured by the
bets an agent would accept, and anyone whose credences break the laws of probability will accept a set
of bets that loses money however things turn out, a so-called *Dutch book*.

### Updating on evidence

The second core norm says how credences change. Bayes's theorem, first stated in an essay by Thomas
Bayes published after his death ([bayes-1763](../sources/bayes-1763.md)), relates the probability of a hypothesis $h$
given evidence $e$ to the probability of the evidence given the hypothesis:

$$
P(h \mid e) = \frac{P(e \mid h)\,P(h)}{P(e)}
$$

*Conditionalization* says that when you learn $e$ and nothing else, your new credence in $h$ should be
your old credence in $h$ given $e$. The *prior* $P(h)$ records how plausible the hypothesis was before;
the *likelihood* $P(e \mid h)$ records how well it predicted what was seen.

A standard example shows why the prior matters. A disease affects 1 person in 1,000. A test detects it
99 percent of the time but also gives a positive result for 5 percent of healthy people. If you test
positive, your chance of having the disease is not 99 percent but about 2 percent. Among 1,000 people
tested, roughly one sick person tests positive, along with about fifty healthy ones.

### Strengths and standard problems

The framework's appeal is that one simple rule explains a great deal. Surprising evidence confirms more
strongly than expected evidence. Agents who start with different priors converge as shared evidence
accumulates. Ockham's razor and the value of varied evidence fall out as consequences. Several problems
are equally standard.

*The problem of the priors*: the theory says how to move from one credence to the next, but not where to
start, and the choice of priors can look arbitrary. *Logical omniscience*: the theory requires assigning
probability 1 to every logical truth, which no real reasoner can do. *Intractability*: when the
hypotheses are very numerous, as with the possible scenes behind a photograph, the calculation itself
is infeasible, and real reasoners rely on approximations ([approximate-bayesian-inference](approximate-bayesian-inference.md)).
*The problem of old evidence*:
Clark Glymour ([1980](../sources/glymour-1980.md)) observed that evidence already known has probability 1,
so learning that a theory predicts it cannot raise the theory's probability, yet the long-known orbit of
Mercury plainly confirmed Einstein's general relativity ([problem-of-old-evidence](problem-of-old-evidence.md)).

The deepest problem concerns the space of hypotheses itself. Conditionalization only redistributes
credence among possibilities already on the list. It has nothing to say about the moment a scientist
first thinks of a new theory, or a learner first acquires a concept. John Earman
([1992](../sources/earman-1992.md)) called this the *problem of new theory*
([problem-of-new-theory](problem-of-new-theory.md)). Its general form is the problem
of [unknown unknowns](unawareness.md) ([conditionalization-cannot-model-awareness-growth](../claims/conditionalization-cannot-model-awareness-growth.md)).

### In plain terms

Bayesian inference is a recipe for changing your mind. You start with how likely you think something is.
When new evidence comes in, you ask how likely that evidence would be if your idea were true, compared
with if it were false, and you adjust your confidence up or down accordingly. The recipe is exact and
powerful, which is why statisticians, scientists and programmers use it. It has a blind spot, though: it
can only weigh up possibilities you have already thought of. When something comes along that you never
imagined, the recipe cannot cope ([conditionalization-cannot-model-awareness-growth](../claims/conditionalization-cannot-model-awareness-growth.md)).

### See also

- [problem-of-old-evidence](problem-of-old-evidence.md) — Glymour's objection that known evidence cannot confirm, and
  the replies to it.
- [approximate-bayesian-inference](approximate-bayesian-inference.md) — how reasoners cope when the hypothesis space is
  specified but too large to compute over.
- [unawareness](unawareness.md) — unknown unknowns: possibilities outside the agent's space of hypotheses,
  the setting conditionalization does not cover.
- [conditionalization-cannot-model-awareness-growth](../claims/conditionalization-cannot-model-awareness-growth.md) — the claim that coming to entertain a new
  possibility is not a Bayesian update.
- [rationalist-movement](rationalist-movement.md) — the online community that takes Bayesian reasoning as its ideal.
- [rationalism](rationalism.md) — the classical dispute between reason and experience as sources of
  knowledge, from which Bayesianism descends on the empiricist side.
- [epistemology](epistemology.md) — the field in which Bayesian epistemology is the leading formal theory of
  rational belief.
